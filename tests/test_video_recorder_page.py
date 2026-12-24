"""The script of the video recorder page, run by node on pretended browser objects."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

import mv

SCRIPT = Path(mv.__file__).parent / "examples/media_recording/static/video_recorder.js"


@pytest.fixture(scope="module")
def page_run():
    if not shutil.which("node"):
        pytest.skip("needs node")
    run = Path(__file__).with_name("video_recorder_run.js")
    done = subprocess.run(
        ["node", str(run), str(SCRIPT)], capture_output=True, text=True, timeout=60
    )
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout)


def test_the_camera_button_takes_effect_during_a_recording(page_run):
    assert page_run["segments"][:3] == ["environment", "user", "environment"]


@pytest.mark.parametrize(
    "case, reason",
    [("refusedCamera", "no front camera"), ("cannotRecord", "mimeType not supported")],
)
def test_an_error_ends_the_recording_and_is_shown(page_run, case, reason):
    state = page_run[case]
    assert reason in state["status"]
    assert (state["button"], state["camerasOpen"]) == ("Start Recording", 0)


def test_a_refused_segment_is_not_called_saved(page_run):
    assert "Upload failed: not a plain name" in page_run["said"]
    assert not any("Saved" in text for text in page_run["said"])
