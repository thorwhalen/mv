"""What OverlayManager keeps to draw."""

import numpy as np

from mv.wip.live_qr_codes import OverlayManager


def _text(text, position):
    return {"text": text, "position": position}


def _shown(manager):
    return [item["text"] for item, _ in manager.overlays["texts"]]


def test_a_text_replaces_the_earlier_one_at_its_position():
    manager = OverlayManager()
    for value in ("1", "2", "3"):
        manager.update({"texts": [_text(f"H {value}", (20, 30))]})
        manager.update({"texts": [_text(f"C {value}", [20, 60])]})
    assert sorted(_shown(manager)) == ["C 3", "H 3"]


def test_texts_elsewhere_and_those_of_one_update_stay():
    manager = OverlayManager()
    manager.update({"texts": [_text("elsewhere", (0, 0))]})
    manager.update({"texts": [_text("a", (20, 30)), _text("b", (20, 30))]})
    assert _shown(manager) == ["elsewhere", "a", "b"]


def test_a_frame_shows_only_the_latest_text():
    def frame_after(*texts):
        manager = OverlayManager()
        for text in texts:
            manager.update({"texts": [_text(text, (10, 40))]})
        return manager.render(np.zeros((60, 200, 3), dtype=np.uint8))

    assert np.array_equal(frame_after("111", "222"), frame_after("222"))
