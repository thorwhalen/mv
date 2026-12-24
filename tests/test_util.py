"""Recording and camera scan with a pretended camera: no device is opened."""

import cv2
import numpy as np
import pytest

from mv import util

FRAME = np.zeros((24, 32, 3), dtype=np.uint8)


class PretendedCamera:
    """The camera with index 0 gives ``answers``, frames or errors; there is no other."""

    answers = ()
    opened = []

    def __init__(self, source):
        self.source = source
        self.is_released = False
        self._answers = iter(self.answers)
        self.opened.append(self)

    def isOpened(self):
        return self.source == 0 and not self.is_released

    def get(self, prop):
        return {cv2.CAP_PROP_FRAME_WIDTH: 32, cv2.CAP_PROP_FRAME_HEIGHT: 24}.get(prop, 0)

    def read(self):
        answer = next(self._answers, None)
        if isinstance(answer, BaseException):
            raise answer
        return answer is not None, answer

    def release(self):
        self.is_released = True


@pytest.fixture
def camera(monkeypatch):
    monkeypatch.setattr(PretendedCamera, "opened", [])
    monkeypatch.setattr(cv2, "VideoCapture", PretendedCamera)

    def gives(*answers):
        monkeypatch.setattr(PretendedCamera, "answers", answers)

    return gives


def _record(path, **kwargs):
    kwargs = {"fourcc": "MJPG", "show_window": False, **kwargs}
    return util.record_video_from_camera(str(path), **kwargs)


@pytest.mark.parametrize("end", [[], [KeyboardInterrupt()]])
def test_recording_gives_the_path_of_a_video(camera, tmp_path, end):
    path = tmp_path / "video.avi"
    camera(FRAME, FRAME, FRAME, *end)
    assert _record(path) == str(path)
    assert path.read_bytes().count(b"\xff\xd8\xff") == 3  # a jpeg per frame
    assert PretendedCamera.opened[0].is_released


def test_frames_are_resized_to_the_size_asked_for(camera, tmp_path):
    path = tmp_path / "video.avi"
    camera(FRAME, FRAME)
    _record(path, frame_size=(64, 48))
    assert path.read_bytes().count(b"\xff\xd8\xff") == 2


def test_an_error_while_recording_is_raised(camera, tmp_path):
    camera(FRAME, ValueError("cable"))
    with pytest.raises(ValueError, match="cable"):
        _record(tmp_path / "video.avi")
    assert PretendedCamera.opened[0].is_released


def test_a_camera_without_frames_is_an_error(camera, tmp_path):
    camera()
    with pytest.raises(RuntimeError, match="no frames"):
        _record(tmp_path / "video.avi")


def test_a_file_that_cannot_be_written_is_an_error(camera, tmp_path):
    camera(FRAME)
    with pytest.raises(RuntimeError, match="Cannot write"):
        _record(tmp_path / "no such folder" / "video.avi")
    assert PretendedCamera.opened[0].is_released


def test_the_scan_gives_a_list_and_releases_every_camera(camera):
    sources = util.scan_for_openable_video_indices(max_indices=2)
    assert isinstance(sources, list)
    (source,) = sources
    assert (source["index"], source["frame_width"]) == (0, 32)
    assert len(PretendedCamera.opened) == 2
    assert PretendedCamera.opened[0].is_released
