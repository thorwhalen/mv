"""The script of the video recorder page, run by node on pretended browser objects."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

import mv

SCRIPT = Path(mv.__file__).parent / "examples/media_recording/static/video_recorder.js"


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_the_camera_button_takes_effect_during_a_recording():
    run = Path(__file__).with_name("video_recorder_run.js")
    done = subprocess.run(
        ["node", str(run), str(SCRIPT)], capture_output=True, text=True, timeout=60
    )
    assert done.returncode == 0, done.stderr
    result = json.loads(done.stdout)
    assert result["segments"] == ["environment", "user", "environment"]
    # then the front camera is refused, which ends the recording and says why
    assert "no front camera" in result["status"]
    assert result["button"] == "Start Recording"
    assert result["camerasLeftOpen"] == 0
