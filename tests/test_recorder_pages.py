"""The scripts of the two recorder pages, run by node on pretended browser objects."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

import mv

STATIC = Path(mv.__file__).parent / "examples/media_recording/static"


@pytest.fixture(scope="module", params=["video", "audio"])
def page_run(request):
    if not shutil.which("node"):
        pytest.skip("needs node")
    run = Path(__file__).with_name("recorder_run.js")
    done = subprocess.run(
        ["node", str(run), str(STATIC / f"{request.param}_recorder.js")],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert done.returncode == 0, done.stderr
    return {"kind": request.param, **json.loads(done.stdout)}


def _is_recording(state):
    return (state["button"], state["disabled"], state["open"]) == (
        "Stop Recording",
        False,
        1,
    )


def _is_ready(state):
    return (state["button"], state["disabled"], state["open"]) == (
        "Start Recording",
        False,
        0,
    )


def test_pressing_start_twice_starts_one_recording(page_run):
    assert _is_recording(page_run["shown"]["started"])


def test_the_camera_button_takes_effect_during_a_recording(page_run):
    if page_run["kind"] != "video":
        pytest.skip("the audio page has no such button")
    assert page_run["segments"][:3] == ["environment", "user", "environment"]
    assert _is_recording(page_run["shown"]["back"])
    refused = page_run["shown"]["no front camera"]
    assert _is_ready(refused)
    assert "no front camera" in refused["status"]


def test_a_segment_that_was_not_saved_is_reported(page_run):
    shown = page_run["shown"]
    assert _is_recording(shown["segment refused"])
    assert "not saved: the disk is full" in shown["segment refused"]["status"]
    assert "not saved" not in shown["segment saved"]["status"]
    assert _is_ready(shown["stopped, last segment refused"])
    assert "the disk is full" in shown["stopped, last segment refused"]["status"]
    assert "not saved" not in shown["started after that"]["status"]


@pytest.mark.parametrize("when", ["later", "at once"])
def test_a_recorder_that_fails_ends_the_recording(page_run, when):
    state = page_run["shown"][f"recorder fails {when}"]
    assert _is_ready(state)
    assert "mimeType not supported" in state["status"]


def test_segments_go_to_the_space_of_the_page(page_run):
    assert set(page_run["urls"]) == {"/upload_chunk/a%3Fb"}
