# Cat Face and Full-Body Detection with OpenCV

A small computer vision project that reads a video file and detects **cat faces** and **human full bodies** frame by frame, using the pre-trained Haar Cascade classifiers that ship with OpenCV.

## Features

- Processes a video file one frame at a time
- Detects frontal cat faces and full human bodies
- Draws a labeled bounding box around each detection: red for cat faces, green for full bodies
- Shows the results live in a window
- Stops when the video ends or when you press `q`

## How It Works

1. Load two Haar Cascade classifiers.
2. Open the video with `cv2.VideoCapture`.
3. Read the next frame, and stop if none is left.
4. Run both classifiers on the frame with `detectMultiScale`.
5. Draw a rectangle and a label for every detection.
6. Display the annotated frame.

| Cascade file | Detects | Box color | Label (green text) |
|---|---|---|---|
| `haarcascade_frontalcatface.xml` | Frontal cat faces | Red | `FACE` |
| `haarcascade_fullbody.xml` | Human full bodies | Green | `full body` |

## Requirements

- Python 3
- OpenCV 4.x (`opencv-python`)

## Installation

```bash
pip install "opencv-python<5"
```

The cascade XML files are included in the package, so no separate download is needed.

## Usage

1. Place your video in the project folder and name it `data.mp4`.
2. Save the script as `main.py` in the same folder.
3. Run it from that folder:

```bash
python main.py
```

4. Press `q` while the video window is active to quit.

## Project Structure

```text
.
├── main.py      # Detection script
├── data.mp4     # Input video
└── README.md
```

## Configuration

Both classifiers are called as `detectMultiScale(frame, 1.1, 5)`:

| Parameter | Value | Effect |
|---|---|---|
| `scaleFactor` | `1.1` | How much the image is scaled down at each search step. Higher values are faster but may miss objects. |
| `minNeighbors` | `5` | How many overlapping detections are needed to accept a result. Higher values reduce false positives but may miss objects. |

## Limitations

- Haar Cascades can produce false positives and miss objects.
- The face classifier is trained for cats, not humans.
- Results depend on lighting, angle, object size and video quality.
- The full-body classifier works best when the whole body is visible and upright.
- Running two classifiers on every full-size frame may be slow for high-resolution video.

## Possible Improvements

- Convert each frame to grayscale before detection
- Resize frames to increase speed
- Match each label's text color to its box color
- Save the annotated video to a file
- Use a deep learning detector for better accuracy
