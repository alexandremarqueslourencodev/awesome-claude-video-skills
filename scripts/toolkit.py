#!/usr/bin/env python3
"""Offline diagnostics, catalog checks, harness adapters and synthetic video smoke test."""
import argparse, json, os, platform, re, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"codex": ".agents/skills", "antigravity": ".agents/skills",
           "gemini": ".gemini/skills", "claude": ".claude/skills",
           "opencode": ".opencode/skills", "cursor": ".cursor/skills"}
def run(args, cwd=None, timeout=60):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, timeout=timeout)
def first_line(command):
    exe = shutil.which(command[0])
    if not exe: return {"available": False}
    try:
        result = run([exe, *command[1:]], timeout=10)
        return {"available": True, "version": (result.stdout or result.stderr).splitlines()[0]}
    except (subprocess.SubprocessError, OSError, IndexError) as error:
        return {"available": True, "version_error": str(error)}
def doctor():
    return {"platform": platform.platform(), "architecture": platform.machine(),
            "cpu_threads": os.cpu_count(), "disk_free_bytes": shutil.disk_usage(ROOT).free,
            "tools": {name: first_line(args) for name, args in {
                "python": [sys.executable, "--version"], "git": ["git", "--version"],
                "node": ["node", "--version"], "ffmpeg": ["ffmpeg", "-version"],
                "ffprobe": ["ffprobe", "-version"], "nvidia-smi": ["nvidia-smi", "-L"],
            }.items()},
            "note": "RAM/GPU and version-specific requirements need separate review; no installs performed."}
def validate():
    cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    ids = [t["id"] for t in cat["tools"]]
    assert len(ids) == len(set(ids)), "duplicate tool ids"
    for tool in cat["tools"]:
        assert re.fullmatch(r"https://github\.com/[^/]+/[^/]+", tool["url"]), tool["url"]
        assert tool["capabilities"] and tool["verification"]
    for path in cat["skills"]:
        p = ROOT / path
        text = p.read_text(encoding="utf-8")
        assert text.startswith("---\nname: " + p.parent.name + "\n"), path
        assert re.search(r"^description: .+", text, re.M), path
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", p.parent.name), path
        assert (ROOT / ".agents" / "skills" / p.parent.name / "SKILL.md").read_text(encoding="utf-8") == text, path
    return {"tools": len(ids), "skills": len(cat["skills"]), "status": "pass", "network": False}
def plan(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    scenes, transitions = data["scenes"], data["transitions"]
    if not scenes or len(transitions) != len(scenes) - 1:
        raise ValueError("expected one transition per adjacent scene pair")
    durations = [float(s["duration"]) for s in scenes]
    if any(not 0 < d <= 3600 for d in durations): raise ValueError("invalid scene duration")
    total = durations[0]
    offsets = []
    for i, tr in enumerate(transitions):
        d = float(tr["duration"])
        if not 0 < d < min(durations[i], durations[i+1]): raise ValueError("invalid overlap")
        if i and d + float(transitions[i-1]["duration"]) >= durations[i]:
            raise ValueError("adjacent transitions overlap inside scene")
        offsets.append(round(total-d, 6))
        total += durations[i+1]-d
    return {"scenes": len(scenes), "transitions": len(transitions),
            "offsets_seconds": offsets, "duration_seconds": round(total, 6)}
def sync(target, destination, apply):
    base = Path(destination).resolve()
    directory = base / TARGETS[target]
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    actions = []
    for src in skills:
        dst = directory / src.parent.name / "SKILL.md"
        if not dst.resolve().is_relative_to(base): raise ValueError("destination escapes workspace")
        if dst.exists() and dst.read_bytes() != src.read_bytes():
            raise FileExistsError(f"conflicting skill, will not overwrite: {dst}")
        actions.append((src, dst))
    if apply:
        for src, dst in actions:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():
                with dst.open("xb") as out: out.write(src.read_bytes())
    return {"mode": "applied" if apply else "dry-run", "target": target,
            "destination": str(directory), "skills": [src.parent.name for src, _ in actions]}
def smoke():
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe: raise RuntimeError("FFmpeg and ffprobe required; run doctor; no auto-install")
    spec = plan(ROOT / "examples" / "four-scenes.json")
    with tempfile.TemporaryDirectory(prefix="video-smoke-") as temp:
        tmp = Path(temp)
        (tmp / "demo.srt").write_text("1\n00:00:00,000 --> 00:00:02,000\nTESTE SINTETICO\n\n2\n00:00:03,000 --> 00:00:05,000\nLEGENDAS DE TESTE\n", encoding="utf-8")
        cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-filter_complex_threads", "1"]
        for color in ("navy", "teal", "maroon", "purple"):
            cmd += ["-f", "lavfi", "-i", f"color=c={color}:s=320x180:r=24:d=2"]
        cmd += ["-f","lavfi","-i","anullsrc=r=48000:cl=stereo"]
        graph = ("[0:v][1:v]xfade=transition=fade:duration=0.5:offset=1.5[v1];"
                 "[v1][2:v]xfade=transition=slideleft:duration=0.5:offset=3[v2];"
                 "[v2][3:v]xfade=transition=wipeup:duration=0.5:offset=4.5[v3];"
                 "[v3]drawtext=text=DEMO:fontsize=20:fontcolor=white:x=(w-tw)/2:y=20+10*sin(t*3),"
                 "subtitles=demo.srt,format=yuv420p[v]")
        cmd += ["-filter_complex", graph, "-map","[v]", "-map","4:a", "-t",str(spec["duration_seconds"]),
                "-c:v","libx264","-threads","2","-c:a","aac","demo.mp4"]
        run(cmd, cwd=tmp, timeout=120)
        probe = json.loads(run([ffprobe,"-v","error","-show_streams","-show_format","-of","json","demo.mp4"], cwd=tmp).stdout)
        video = next(s for s in probe["streams"] if s["codec_type"]=="video")
        assert (video["width"],video["height"]) == (320,180)
        actual = float(probe["format"]["duration"])
        assert abs(actual-spec["duration_seconds"]) <= 0.15, actual
        assert any(s["codec_type"]=="audio" for s in probe["streams"])
        run([ffmpeg,"-v","error","-xerror","-i","demo.mp4","-f","null","-"],cwd=tmp)
        return {"status":"pass","synthetic_only":True,"duration_seconds":actual,"resolution":"320x180",
                "transitions":["fade","slideleft","wipeup"],"text":"drawtext","captions":"SRT burned via libass",
                "audio":"silent AAC test stream","note":"No speech recognition or visual human review tested."}
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action",required=True)
    for action in ("doctor","validate","smoke"): sub.add_parser(action)
    p=sub.add_parser("plan"); p.add_argument("file")
    p=sub.add_parser("sync"); p.add_argument("target",choices=TARGETS);p.add_argument("--destination",default=".");p.add_argument("--apply",action="store_true")
    a=parser.parse_args()
    try:
        if a.action=="doctor": result=doctor()
        elif a.action=="validate": result=validate()
        elif a.action=="smoke": result=smoke()
        elif a.action=="plan": result=plan(a.file)
        else: result=sync(a.target,a.destination,a.apply)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (AssertionError,ValueError,KeyError,OSError,RuntimeError,subprocess.SubprocessError) as error:
        print(f"ERROR: {error}",file=sys.stderr)
        if isinstance(error, subprocess.CalledProcessError): print(error.stderr,file=sys.stderr)
        sys.exit(1)
if __name__=="__main__": main()
