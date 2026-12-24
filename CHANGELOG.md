# Changelog

## 0.0.12

- `record_video_from_camera` raises when the camera gives no frame, when the video file cannot be written, and on any other error. Before, it printed the error and returned the path of a broken or missing file. Ctrl-C, ESC and a camera that stops still end the recording and return the path.
- `scan_for_openable_video_indices` returns a list, as documented, and no longer keeps a camera open. It was a generator, so `next(...)` on its result no longer works.
- `OverlayManager` shows only the latest text at a position. Texts of the last two seconds used to be drawn on top of each other.
- `reverse_video_w_moviepy` works with MoviePy 2; with it, the function used to fall back to ffmpeg. With MoviePy 1, it now does. The reversed video starts with the last frame; it used to ask for one after the end.
- `reverse_video_w_ffmpeg` keeps its temporary files in a directory of its own, removed on error too.
- Media recording example: the server answers 400 to a space, session or timestamp that is not a plain name, and the front/back camera button takes effect during a recording.
