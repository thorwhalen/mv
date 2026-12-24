# mv.wip.video_transforms

A bunch of video transformation tools.

### Functions

| [`reverse_video`](#mv.wip.video_transforms.reverse_video)(input_path[, output_path])          | Reverse both video and audio of a video file using FFmpeg directly.                                     |
|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| [`reverse_video_w_ffmpeg`](#mv.wip.video_transforms.reverse_video_w_ffmpeg)(input_path[, output_path]) | Reverse both video and audio of a video file using FFmpeg directly.                                     |
| [`reverse_video_w_moviepy`](#mv.wip.video_transforms.reverse_video_w_moviepy)(input_path[, ...])        | Reverse both video and audio of a video file, with MoviePy 2 (or, if that fails, with FFmpeg directly). |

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
out the last frame; [`reverse_video_w_ffmpeg()`](#mv.wip.video_transforms.reverse_video_w_ffmpeg) keeps them all.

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
