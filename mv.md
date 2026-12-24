> built 2026-12-24 10:06 UTC from 04cd38a (main) · mv 0.0.12. Details: build_info.json

# index.html.md

# mv

Live video ML pipeline toolbox.

To install:	`pip install mv`

Make it easy to build components for live video processing, to compute video features,
run ML models, and display results.

# Examples

## Record video from camera

```python
from mv.util import record_video_from_camera

# To record and save to a file (auto-named if not given):
record_video_from_camera()  # Press ESC or Ctrl+C to stop

# Or specify a filename:
record_video_from_camera("my_recording.mp4")
```

## Reverse video

```py
import mv.wip.video_transforms as vt

reversed_video_path = vt.reverse_video_w_moviepy(
    "input.mp4", "output.mp4"
)  # needs moviepy>=2
```

or, with only builtins (but you need `ffmpeg` installed on your system)

```py
import mv.wip.video_transforms as vt

reversed_video_path = vt.reverse_video_w_ffmpeg("input.mp4", "output.mp4")
```

## OverlayManager: Manages persistent overlays on video frames.

To see examples of use, choose one of the four (`1` to `4`) and show a QR code to the camera (press `q` to stop):

```py
from mv.wip.live_qr_codes import run_example_with_qr_detector

run_example_with_qr_detector(3)
```

# More examples (for images)

## Make qr code

```py
>>> qr_img = create_qr_code("https://www.example.com")
>>> qr_img.size
(410, 410)
```

## grid_image: Create a grid of images from a list of images.

```py
>>> from PIL import Image
>>> img1 = Image.new('RGB', (100, 100), color='red')
>>> img2 = Image.new('RGB', (100, 100), color='blue')
>>> img3 = Image.new('RGB', (100, 100), color='green')
>>> img4 = Image.new('RGB', (100, 100), color='yellow')
>>> imgs = [img1, img2, img3, img4]
>>> grid = grid_image(imgs, n_rows=2, n_cols=2, v_padding=10, h_padding=10)
>>> grid.size  # Check the size of the resulting grid image
(220, 220)
```


# api.html.md

# API reference

| [`mv`](_autosummary/mv.html.md#module-mv)   | Tools to extract features from live video   |
|-----------------------------------------------------------------|---------------------------------------------|


# _autosummary/mv.html.md

# mv

Tools to extract features from live video

### Modules

| [`util`](_autosummary/mv.util.html.md#module-mv.util)   | Utility functions for the mv package.   |
|------------------------------------------------------------------------|-----------------------------------------|
| [`wip`](_autosummary/mv.wip.html.md#module-mv.wip)     | mv WIPs                                 |


# _autosummary/mv.util.html.md

# mv.util

Utility functions for the mv package.

### Functions

| [`record_video_from_camera`](_autosummary/mv.util.html.md#mv.util.record_video_from_camera)([filename, source, ...])   | Record video from the camera and save to a file.                      |
|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`scan_for_openable_video_indices`](_autosummary/mv.util.html.md#mv.util.scan_for_openable_video_indices)([...])              | Scans for video capture devices by trying indices 0 to max_indices-1. |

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


# _autosummary/mv.wip.html.md

# mv.wip

mv WIPs

### Modules

| [`live_qr_codes`](_autosummary/mv.wip.live_qr_codes.html.md#module-mv.wip.live_qr_codes)       | Live QR code detection and decoding    |
|--------------------------------------------------------------------------------------------------|----------------------------------------|
| [`video_transforms`](_autosummary/mv.wip.video_transforms.html.md#module-mv.wip.video_transforms) | A bunch of video transformation tools. |


# _autosummary/mv.wip.live_qr_codes.html.md

# mv.wip.live_qr_codes

Live QR code detection and decoding

### Functions

| `compute_display_data_example1`(...)                                                         |                                                                                                               |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| `compute_display_data_example2`(...)                                                         |                                                                                                               |
| [`compute_display_data_example3`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.compute_display_data_example3)(...)          | Example 3: Always display the mean HCL values computed from the entire frame.                                 |
| [`compute_display_data_example4`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.compute_display_data_example4)(...)          | Example 4: Display the mean HCL values (computed from the QR code region) and the decoded QR text in a table. |
| [`create_qr_code`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.create_qr_code)(data, \*[, fill_color, ...]) | Generate a QR code image for a given string with customizable colors and dimensions.                          |
| [`default_displayer`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.default_displayer)(frame, display_data)      | Updates the persistent overlays and then displays the frame.                                                  |
| [`dotpath_to_pyobj`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.dotpath_to_pyobj)(dotpath)                   | Convert a dotpath (e.g., "a.b.c") to a Python object (e.g., a.b.c).                                           |
| [`grid_image`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.grid_image)(imgs, \*[, n_rows, n_cols, ...]) | Create a grid of images from a list of images.                                                                |
| `make_qr_detector`()                                                                         |                                                                                                               |
| `run_example_with_qr_detector`([...])                                                        |                                                                                                               |
| `run_video_pipeline`(detector, ...[, source])                                                |                                                                                                               |
| `video_capture`([source])                                                                    |                                                                                                               |

### Classes

| [`OverlayManager`](_autosummary/mv.wip.live_qr_codes.html.md#mv.wip.live_qr_codes.OverlayManager)([overlay_duration])   | Manages persistent overlays on video frames.   |
|---------------------------------------------------------------------------------------|------------------------------------------------|

### *class* mv.wip.live_qr_codes.OverlayManager(overlay_duration=2.0)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Manages persistent overlays on video frames.

Each overlay (polygon or text) is stored along with a timestamp.
When rendering, only overlays added within the last `overlay_duration`
seconds are drawn. A text replaces the one that an earlier update put at the same
position, so a changing figure at a fixed place stays readable.

#### render(frame)

Renders all overlays that are still fresh onto the frame.

#### update(new_overlays)

Adds new overlay items from the provided dictionary.

### mv.wip.live_qr_codes.compute_display_data_example3(detection_result, frame)

Example 3: Always display the mean HCL values computed from the entire frame.
The values are rendered as a table in the top‐left corner, with fixed-width formatting.

### mv.wip.live_qr_codes.compute_display_data_example4(detection_result, frame)

Example 4: Display the mean HCL values (computed from the QR code region)
and the decoded QR text in a table. The overlay is only updated if a QR code
is detected (or was recently detected).

### mv.wip.live_qr_codes.create_qr_code(data, `*`, fill_color='black', back_color='white', box_size=10, border=4, \*\*extra_qrcode_kwargs)

Generate a QR code image for a given string with customizable colors and dimensions.

* **Parameters:**
  * **data** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – The string to encode into the QR code.
  * **fill_color** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* *optional*) – Color of the QR code modules. Defaults to ‘black’.
  * **back_color** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *,* *optional*) – Color of the background. Defaults to ‘white’.
  * **box_size** ([*int*](https://docs.python.org/3/builtins/functions.html#int) *,* *optional*) – Size of each box in pixels. Defaults to 10.
  * **border** ([*int*](https://docs.python.org/3/builtins/functions.html#int) *,* *optional*) – Width of the border (in boxes). Defaults to 4.
  * **\*\*extra_qrcode_kwargs** – Additional keyword arguments for the qrcode.QRCode constructor.
* **Returns:**
  The generated QR code image.
* **Return type:**
  PIL.Image.Image

### Examples

```pycon
>>> qr_img = create_qr_code("https://www.example.com")
>>> qr_img.size
(410, 410)
```

### mv.wip.live_qr_codes.default_displayer(frame, display_data)

Updates the persistent overlays and then displays the frame.

This function updates the global OverlayManager with any new overlays
provided in display_data, renders all persistent overlays on the frame,
and then shows the result.

### mv.wip.live_qr_codes.dotpath_to_pyobj(dotpath)

Convert a dotpath (e.g., “a.b.c”) to a Python object (e.g., a.b.c).

* **Parameters:**
  **dotpath** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The dotpath string to convert.
* **Returns:**
  The Python object corresponding to the dotpath.
* **Return type:**
  [*object*](https://docs.python.org/3/builtins/functions.html#object)
* **Raises:**
  * [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If the dotpath is empty or invalid.
  * [**ImportError**](https://docs.python.org/3/builtins/exceptions.html#ImportError) – If the module cannot be imported.
  * [**AttributeError**](https://docs.python.org/3/builtins/exceptions.html#AttributeError) – If the attribute cannot be found in the module.

### mv.wip.live_qr_codes.grid_image(imgs, `*`, n_rows=None, n_cols=1, v_padding=0, h_padding=0, convert_to_rgb=True)

Create a grid of images from a list of images.

#### NOTE
Requires PIL

* **Parameters:**
  * **imgs** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *of* *PIL.Image.Image*) – List of images to arrange in a grid.
  * **n_rows** ([*int*](https://docs.python.org/3/builtins/functions.html#int) *,* *optional*) – Number of rows in the grid. If None, computed from n_cols and len(imgs).
  * **n_cols** ([*int*](https://docs.python.org/3/builtins/functions.html#int) *,* *optional*) – Number of columns in the grid. Default is 1. If None, computed from n_rows and len(imgs).
  * **v_padding** ([*int*](https://docs.python.org/3/builtins/functions.html#int)) – Vertical padding between images in pixels. Default is 0.
  * **h_padding** ([*int*](https://docs.python.org/3/builtins/functions.html#int)) – Horizontal padding between images in pixels. Default is 0.
  * **convert_to_rgb** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – If True, convert images to RGB mode. Default is True.
* **Returns:**
  A new image with all input images arranged in a grid.
* **Return type:**
  PIL.Image.Image
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If `imgs` is empty or both `n_rows` and `n_cols` are None.

### Examples

```pycon
>>> from PIL import Image
>>> img1 = Image.new('RGB', (100, 100), color='red')
>>> img2 = Image.new('RGB', (100, 100), color='blue')
>>> img3 = Image.new('RGB', (100, 100), color='green')
>>> img4 = Image.new('RGB', (100, 100), color='yellow')
>>> imgs = [img1, img2, img3, img4]
>>> grid = grid_image(imgs, n_rows=2, n_cols=2, v_padding=10, h_padding=10)
>>> grid.size  # Check the size of the resulting grid image
(220, 220)
```


# _autosummary/mv.wip.video_transforms.html.md

# mv.wip.video_transforms

A bunch of video transformation tools.

### Functions

| [`reverse_video`](_autosummary/mv.wip.video_transforms.html.md#mv.wip.video_transforms.reverse_video)(input_path[, output_path])          | Reverse both video and audio of a video file using FFmpeg directly.                                     |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| [`reverse_video_w_ffmpeg`](_autosummary/mv.wip.video_transforms.html.md#mv.wip.video_transforms.reverse_video_w_ffmpeg)(input_path[, output_path]) | Reverse both video and audio of a video file using FFmpeg directly.                                     |
| [`reverse_video_w_moviepy`](_autosummary/mv.wip.video_transforms.html.md#mv.wip.video_transforms.reverse_video_w_moviepy)(input_path[, ...])        | Reverse both video and audio of a video file, with MoviePy 2 (or, if that fails, with FFmpeg directly). |

### mv.wip.video_transforms.reverse_video(input_path, output_path=None)

Reverse both video and audio of a video file using FFmpeg directly.
This is a more reliable approach that works at a lower level.

### Parameters

input_path (str): Path to the input video file
output_path (str, optional): Path for the output reversed video file.

> If not provided, will use the input filename with ‘_reversed’ added.

### Returns

str: Path to the reversed video file

### Example

```python
reversed_video_path = reverse_video_w_ffmpeg("input.mp4", "output.mp4")
```

### mv.wip.video_transforms.reverse_video_w_ffmpeg(input_path, output_path=None)

Reverse both video and audio of a video file using FFmpeg directly.
This is a more reliable approach that works at a lower level.

### Parameters

input_path (str): Path to the input video file
output_path (str, optional): Path for the output reversed video file.

> If not provided, will use the input filename with ‘_reversed’ added.

### Returns

str: Path to the reversed video file

### Example

```python
reversed_video_path = reverse_video_w_ffmpeg("input.mp4", "output.mp4")
```

### mv.wip.video_transforms.reverse_video_w_moviepy(input_path, output_path=None)

Reverse both video and audio of a video file, with MoviePy 2 (or, if that fails, with
FFmpeg directly). When the number of frames per second is not whole, MoviePy may leave
out the last frame; [`reverse_video_w_ffmpeg()`](_autosummary/mv.wip.video_transforms.html.md#mv.wip.video_transforms.reverse_video_w_ffmpeg) keeps them all.

### Parameters

input_path (str): Path to the input video file
output_path (str, optional): Path for the output reversed video file.

> If not provided, will use the input filename with ‘_reversed’ added.

### Returns

str: Path to the reversed video file

### Example

```python
reversed_video_path = reverse_video_w_moviepy("input.mp4", "output.mp4")
```


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-24 10:06 UTC** from commit 04cd38a on branch main, for **mv 0.0.12** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 04cd38adcaaf4ff81a5ba4c7745c9bcdd8d42316 |
| Branch              | main                                     |
| Tags at this commit | 0.0.12                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/mv         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/mv                                                                 |
| Run          | 51561635755                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | bc49d4ad48626f49d8f69c0da10131ceaa3b5dfc (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #923521                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.12, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/mv && cd mv
git checkout 04cd38adcaaf4ff81a5ba4c7745c9bcdd8d42316
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


