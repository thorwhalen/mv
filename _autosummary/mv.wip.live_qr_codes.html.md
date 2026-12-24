# mv.wip.live_qr_codes

Live QR code detection and decoding

### Functions

| `compute_display_data_example1`(...)                                                         |                                                                                                               |
|----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| `compute_display_data_example2`(...)                                                         |                                                                                                               |
| [`compute_display_data_example3`](#mv.wip.live_qr_codes.compute_display_data_example3)(...)          | Example 3: Always display the mean HCL values computed from the entire frame.                                 |
| [`compute_display_data_example4`](#mv.wip.live_qr_codes.compute_display_data_example4)(...)          | Example 4: Display the mean HCL values (computed from the QR code region) and the decoded QR text in a table. |
| [`create_qr_code`](#mv.wip.live_qr_codes.create_qr_code)(data, \*[, fill_color, ...]) | Generate a QR code image for a given string with customizable colors and dimensions.                          |
| [`default_displayer`](#mv.wip.live_qr_codes.default_displayer)(frame, display_data)      | Updates the persistent overlays and then displays the frame.                                                  |
| [`dotpath_to_pyobj`](#mv.wip.live_qr_codes.dotpath_to_pyobj)(dotpath)                   | Convert a dotpath (e.g., "a.b.c") to a Python object (e.g., a.b.c).                                           |
| [`grid_image`](#mv.wip.live_qr_codes.grid_image)(imgs, \*[, n_rows, n_cols, ...]) | Create a grid of images from a list of images.                                                                |
| `make_qr_detector`()                                                                         |                                                                                                               |
| `run_example_with_qr_detector`([...])                                                        |                                                                                                               |
| `run_video_pipeline`(detector, ...[, source])                                                |                                                                                                               |
| `video_capture`([source])                                                                    |                                                                                                               |

### Classes

| [`OverlayManager`](#mv.wip.live_qr_codes.OverlayManager)([overlay_duration])   | Manages persistent overlays on video frames.   |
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
