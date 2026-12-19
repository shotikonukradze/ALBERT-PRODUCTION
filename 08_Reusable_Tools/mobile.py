"""Export a size-limited Android MP4 from a completed WonderLoop master."""
from pathlib import Path
import hashlib
import json
import subprocess as sp
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 15_000_000
AUDIO_K = 128

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def probe(path):
    data = json.loads(sp.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,codec_name,width,height,duration,nb_frames,avg_frame_rate,pix_fmt,sample_rate",
        "-of", "json", str(path)]))
    streams = {s["codec_type"]: s for s in data["streams"]}
    return streams["video"], streams["audio"]

def ffmpeg(*args):
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-y", *map(str, args)], check=True)

def validate(path, seconds):
    v, a = probe(path)
    if (v["width"], v["height"], v["codec_name"], v["pix_fmt"], v["avg_frame_rate"]) != (
            720, 1280, "h264", "yuv420p", "30/1"):
        raise ValueError("Unexpected mobile picture format")
    if a["codec_name"] != "aac" or a["sample_rate"] != "48000":
        raise ValueError("Unexpected mobile sound format")
    if any(abs(float(track["duration"]) - seconds) > .04 for track in (v, a)):
        raise ValueError("Mobile duration mismatch")
    if abs(int(v["nb_frames"]) - seconds * 30) > 1 or not 0 < path.stat().st_size < LIMIT:
        raise ValueError("Mobile frame count or size outside specification")
    ffmpeg("-i", path, "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-")
    return {"bytes": path.stat().st_size, "video": v, "audio": a,
            "sha256": digest(path), "decoded": True}

def export(master):
    master = Path(master).resolve(strict=True)
    previews = ROOT / "06_Previews"
    cache = ROOT / "09_Cache"
    qa = ROOT / "13_Quality_Control"
    for folder in (previews, cache, qa):
        folder.mkdir(exist_ok=True)
    out = previews / (master.stem + ("_MOBILE.mp4" if master.stem == "EP02_EARTH_ROTATION" else "_Mobile_720p.mp4"))
    receipt = qa / (out.stem + ".json")
    source_hash = digest(master)
    preset = digest(Path(__file__))
    video, _ = probe(master)
    seconds = float(video["duration"])
    if (video["width"], video["height"]) != (1080, 1920):
        raise ValueError("Expected the portrait full-quality master")
    if out.exists() and receipt.exists():
        old = json.loads(receipt.read_text("utf8"))
        if (old.get("master_sha256") == source_hash and old.get("preset_sha256") == preset
                and old.get("sha256") == digest(out) and out.stat().st_size < LIMIT):
            print("Reusing verified mobile preview", out, out.stat().st_size, "bytes")
            return out
    # Reserve 4% for the MP4 container and encoder variation, including audio.
    kbps = min(3500, int(LIMIT * .96 * 8 / seconds / 1000) - AUDIO_K)
    with tempfile.TemporaryDirectory(prefix="mobile-", dir=cache) as work:
        tmp = Path(work) / "preview.mp4"
        for _ in range(3):
            if kbps <= 0:
                raise ValueError("Audio alone exceeds the budget for this duration")
            options = ["-i", master, "-map", "0:v:0", "-map_metadata", "-1",
                       "-vf", "fps=30,scale=720:1280:flags=lanczos,setsar=1",
                       "-c:v", "libx264", "-profile:v", "high", "-level:v", "3.1",
                       "-pix_fmt", "yuv420p", "-preset", "medium", "-g", 60,
                       "-b:v", f"{kbps}k", "-maxrate", "4000k", "-bufsize", "6000k",
                       "-passlogfile", Path(work) / "analysis"]
            ffmpeg(*options, "-pass", 1, "-an", "-f", "null", "-")
            ffmpeg(*options, "-pass", 2, "-map", "0:a:0", "-c:a", "aac", "-b:a",
                   f"{AUDIO_K}k", "-ac", 2, "-ar", 48000, "-movflags", "+faststart", tmp)
            if tmp.stat().st_size < LIMIT:
                break
            kbps = int(kbps * .93 * LIMIT / tmp.stat().st_size)
        result = validate(tmp, seconds)
        if digest(master) != source_hash:
            raise ValueError("Source changed during export")
        result.update(master=master.name, master_sha256=source_hash, preset_sha256=preset)
        tmp.replace(out)
        receipt.write_text(json.dumps(result, indent=2) + "\n", encoding="utf8", newline="\n")
    print("Verified mobile preview", out, result["bytes"], "bytes")
    return out

if __name__ == "__main__":
    export(sys.argv[1])
