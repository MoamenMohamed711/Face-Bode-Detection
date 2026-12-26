# Object Detection in Videos with OpenCV

Detects **human faces** and **full bodies** in a video, frame by frame, using the pre-trained Haar Cascade classifiers that ship with OpenCV.

![Sample output in color](assets/color.png)

*Screenshot from the original project, whose box colors and frame size differ from this version.*

## Features

- Processes a video file one frame at a time
- Resizes each frame to 640×360 for faster processing
- Draws a labeled box around each detection: red for faces (black `FACE` label), green for full bodies (green `full body` label)
- Shows the results live in a window
- Stops when the video ends or when you press `q`

## Project Structure

```text
.
├── main.py              # Detection script
├── requirements.txt
├── notebooks/
│   └── Object_detection_video.ipynb   # Step-by-step walkthrough
├── data/
│   ├── peoplenyc.mp4    # Default input video
│   └── SampleVid.mp4    # Second sample video
└── assets/              # Output screenshots
```

## Installation

```bash
pip install -r requirements.txt
```

The cascade XML files are included in the OpenCV package.

## Usage

```bash
python main.py
```

To try another video, change `VIDEO_PATH` in `main.py`. Press `q` in the video window to quit.

## Notebook

The notebook explains the approach step by step, first on grayscale frames and then on color frames. To run it:

```bash
pip install notebook
jupyter notebook notebooks/Object_detection_video.ipynb
```

## Detection Settings

`main.py` calls `detectMultiScale(frame, 1.2, 3)`:

| Parameter | Value | Effect |
|---|---|---|
| `scaleFactor` | `1.2` | Image scale step. Higher is faster but may miss objects. |
| `minNeighbors` | `3` | Overlapping detections needed. Higher means fewer false positives but may miss objects. |

## Limitations

- Haar Cascades can produce false positives and miss objects.
- The face classifier works best on faces looking straight at the camera.
- Resizing to 640×360 can make small or distant faces hard to detect, and distorts videos that are not 16:9.

## Credits

Based on [deep28vish](https://github.com/deep28vish)'s object detection in video project, part of a series covering [images](https://github.com/deep28vish/Object-Detection-Images-OpenCV) and [webcam](https://github.com/deep28vish/Object-Detection-Webcam-OpenCV).

`peoplenyc.mp4` comes from [Vidsplay](https://www.vidsplay.com/peoplenyc.html).
