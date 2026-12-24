"""Reversing a video, for real where ffmpeg is there, and with a pretended ffmpeg."""

import os
import re
import shutil
import subprocess
import tempfile

import pytest

from mv.wip import video_transforms

needs_ffmpeg = pytest.mark.skipif(
    not (shutil.which("ffmpeg") and shutil.which("ffprobe")), reason="needs ffmpeg"
)


@pytest.fixture
def temp_root(tmp_path, monkeypatch):
    root = tmp_path / "temp"
    root.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(root))
    return root


def _loudness(path, start):
    """The mean volume, in dB, of a quarter of a second."""
    done = subprocess.run(
        ["ffmpeg", "-ss", str(start), "-t", "0.25", "-i", str(path)]
        + ["-vn", "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(re.search(r"mean_volume: (\S+) dB", done.stderr).group(1))


def _brightness(path, frame):
    import cv2

    capture = cv2.VideoCapture(str(path))
    frames = []
    while True:
        ret, image = capture.read()
        if not ret:
            break
        frames.append(image.mean())
    capture.release()
    return frames[frame]


@pytest.fixture
def fading_video(tmp_path):
    """One second that fades in from black to white, and from silence to a sound."""
    path = tmp_path / "in put.mp4"
    subprocess.run(
        ["ffmpeg", "-loglevel", "error"]
        + ["-f", "lavfi", "-i", "color=white:size=64x48:rate=10:duration=1"]
        + ["-f", "lavfi", "-i", "sine=frequency=440:duration=1"]
        + ["-vf", "fade=in:0:10", "-af", "afade=in:d=1:curve=exp", "-pix_fmt", "yuv420p", str(path)],
        check=True,
    )
    return path


@needs_ffmpeg
@pytest.mark.parametrize("tool", ["ffmpeg", "moviepy"])
def test_the_last_frame_comes_first(fading_video, tmp_path, temp_root, monkeypatch, tool):
    if tool == "moviepy":
        pytest.importorskip("moviepy", minversion="2")
        # and it must do so itself, not by falling back
        monkeypatch.delattr(video_transforms, "reverse_video_w_ffmpeg")
    reverse = getattr(video_transforms, f"reverse_video_w_{tool}")
    output = tmp_path / "output.mp4"
    assert reverse(str(fading_video), str(output)) == str(output)
    assert _brightness(fading_video, 0) < 60 < 180 < _brightness(fading_video, -1)
    assert _brightness(output, -1) < 60 < 180 < _brightness(output, 0)
    assert _loudness(output, 0.05) > _loudness(output, 0.7) + 10
    assert os.listdir(temp_root) == []


def test_no_temporary_file_is_left_after_an_error(tmp_path, temp_root, monkeypatch):
    def run(command, **kwargs):
        with open(command[-1], "w") as file:  # what ffmpeg had written until it failed
            file.write("half a video")
        raise subprocess.CalledProcessError(1, command)

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(subprocess.CalledProcessError):
        video_transforms.reverse_video_w_ffmpeg(str(tmp_path / "input.mp4"))
    assert os.listdir(temp_root) == []
