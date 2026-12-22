#!/usr/bin/env python3
"""Three views of one run, cut from the omni_nav360 project video.

Left: the map the robot builds. Top right: its stitched 360 degree camera image.
Bottom right: the simulated room. The recording is only cropped and sped up 6x.

    python scripts/robot_views.py path/to/omni_nav360_video.mp4

Needs ffmpeg with libwebp.
"""
import pathlib
import subprocess
import sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
START, END, SPEED, FPS = 7, 47.5, 6, 12
STILL = 37                                      # second of the video shown when motion is switched off
GRAPH = (
    "[0:v]{time}split=3[a][b][c];"
    "[a]crop=864:532:900:116,scale=852:524:flags=lanczos[map];"
    "[b]crop=926:207:760:731,scale=828:186:flags=lanczos[camera];"
    "[c]crop=700:278:30:238,scale=828:326:flags=lanczos[room];"
    "color=c={page}:s=1692x524:r=12[bg];[bg][map]overlay=0:0:shortest=1[x];"
    "[x][camera]overlay=864:0[y];[y][room]overlay=864:198{end}"
)


def main(video):
    jobs = []
    for theme, page in (("dark", "0x0d1117"), ("light", "0xffffff")):
        moving = GRAPH.format(time=f"setpts=PTS/{SPEED},fps={FPS},", page=page, end=",tpad=stop_mode=clone:stop_duration=1.5")
        still = GRAPH.format(time="", page=page, end="")
        webp = ["-c:v", "libwebp_anim", "-quality", "62", "-compression_level", "5", "-loop", "0", "-an"]
        for name, cut, graph, extra in (
            (f"omninav-{theme}.webp", ["-ss", str(START), "-to", str(END)], moving, webp),
            (f"omninav-{theme}-still.webp", ["-ss", str(STILL)], still, ["-frames:v", "1", "-c:v", "libwebp", "-quality", "80"]),
        ):
            jobs.append((name, subprocess.Popen(["ffmpeg", "-v", "error", "-y", *cut, "-i", video, "-filter_complex", graph, *extra, str(OUT / name)])))
    for name, job in jobs:
        if job.wait():
            sys.exit(f"ffmpeg failed for {name}")
        print(name, (OUT / name).stat().st_size // 1024, "kB")


if __name__ == "__main__":
    main(sys.argv[1])
