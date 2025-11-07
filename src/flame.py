import cv2
import numpy as np

def flame_detect(frame_bgr):
    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)

    lower = np.array([0, 0, 200])
    upper = np.array([180, 70, 255])

    mask = cv2.inRange(hsv, lower, upper)

    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    result = frame_bgr.copy()
    result[mask > 0] = (0,255,0)

    flame_pixels = int(cv2.countNonZero(mask))

    return mask, result, flame_pixels