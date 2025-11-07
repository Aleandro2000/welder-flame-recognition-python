# Welding Flame Detection (Python + OpenCV)

This project demonstrates a simple welding flame / welding arc detection
using OpenCV in Python.

The detection is based on HSV thresholding -- welding arc is saturated
overexposed white, so we filter high luminosity pixels.

------------------------------------------------------------------------

## Structure

  -----------------------------------------------------------------------
  file                         purpose
  ---------------------------- ------------------------------------------
  `flame_detect.py`            contains `detect_flame(frame)` function

  `main.py`                    simple example which loops frames from
                               video and visualizes detection
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Requirements

    opencv-python==4.10.0.84
    numpy==2.1.1
    fastapi==0.115.0
    uvicorn==0.30.6

Install:

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## detect_flame(frame)

Returns:

``` python
mask, result, flame_pixels
```

-   `mask` -- binary mask of detected arc
-   `result` -- frame with arc highlighted in green
-   `flame_pixels` -- number of detected pixels

------------------------------------------------------------------------

## Example usage

``` python
import cv2
from flame_detect import detect_flame

cap = cv2.VideoCapture("weld.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    mask, result, flame_pixels = detect_flame(frame)

    cv2.imshow("raw", frame)
    cv2.imshow("mask", mask)
    cv2.imshow("detect", result)

    if cv2.waitKey(1)==27:
        break
```

------------------------------------------------------------------------

## Notes / tuning

Values in HSV threshold should be tuned per camera exposure.

------------------------------------------------------------------------