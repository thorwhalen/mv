# mv.util

Utility functions for the mv package.

### Functions

| [`record_video_from_camera`](#mv.util.record_video_from_camera)([filename, source, ...])   | Record video from the camera and save to a file.                      |
|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`scan_for_openable_video_indices`](#mv.util.scan_for_openable_video_indices)([...])              | Scans for video capture devices by trying indices 0 to max_indices-1. |

### mv.util.record_video_from_camera(filename=None, source=0, fourcc='mp4v', fps=20.0, frame_size=None, show_window=True, window_name='Recording (ESC or Ctrl+C to stop)')

Record video from the camera and save to a file.

* **Parameters:**
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output video file path. If None, auto-generates a timestamped filename.
  * **source** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Camera index (default 0).
  * **fourcc** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – FourCC code for video encoding (default ‘mp4v’ for .mp4).
  * **fps** ([`float`](https://docs.python.org/3/builtins/functions.html#float)) – Frames per second.
  * **frame_size** ([`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)) – (width, height). If None, uses camera’s default.
  * **show_window** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to display a live preview window.
  * **window_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of the preview window.

Stops recording on KeyboardInterrupt, on the ESC key, or when the camera gives no
more frames.

* **Returns:**
  The path of the video file.
* **Raises:**
  [**RuntimeError**](https://docs.python.org/3/builtins/exceptions.html#RuntimeError) – If the camera or the video file cannot be opened, or if the camera
      gives no frame at all. Any other error during the recording is raised too.

### mv.util.scan_for_openable_video_indices(properties=('frame_width', 'frame_height', 'fps', 'zoom', 'backend'), `*`, max_indices=5, verbose=False)

Scans for video capture devices by trying indices 0 to max_indices-1.

* **Parameters:**
  * **max_indices** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – The maximum number of indices to test.
  * **verbose** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, print status messages.
* **Returns:**
  A list of dictionaries, each containing information
  : about an openable video source.
    For example:
    > {‘index’: 0,
    > : ’frame_width’: 640.0,
    >   ‘frame_height’: 480.0,
    >   ‘fps’: 30.0}
    <br/>
    If no additional information is available,
    the dict will contain the index and any properties that could be queried.
* **Return type:**
  *List*[[*dict*](https://docs.python.org/3/builtins/stdtypes.html#dict)]
