from pathlib import Path
import subprocess
import sys

from create_demo_gif import FPS, H, W, make_frames

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "data-craft-demo-silent.mp4"


def get_ffmpeg_exe():
    try:
        import imageio_ffmpeg
    except ImportError as exc:
        raise SystemExit(
            "Missing imageio-ffmpeg. Install it or run with PYTHONPATH pointing "
            "to the local dependency folder."
        ) from exc
    return imageio_ffmpeg.get_ffmpeg_exe()


def main():
    frames = make_frames()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg = get_ffmpeg_exe()

    cmd = [
        ffmpeg,
        "-y",
        "-f",
        "rawvideo",
        "-vcodec",
        "rawvideo",
        "-s",
        f"{W}x{H}",
        "-pix_fmt",
        "rgb24",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-profile:v",
        "high",
        "-crf",
        "18",
        "-movflags",
        "+faststart",
        str(OUT),
    ]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    for frame in frames:
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close()
    stdout, stderr = proc.communicate()
    if proc.returncode != 0:
        sys.stdout.buffer.write(stdout)
        sys.stderr.buffer.write(stderr)
        raise SystemExit(proc.returncode)

    print(f"Saved {OUT}")
    print(f"Frames: {len(frames)}  Duration: {len(frames) / FPS:.1f}s")


if __name__ == "__main__":
    main()
