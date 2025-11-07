import cv2
from src.flame import flame_detect

cap = cv2.VideoCapture("assets/welder.mp4")

while True:
    ret, frame = cap.read()

    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    mask, result, flame_pixels = flame_detect(frame)

    cv2.imshow("raw", frame)
    cv2.imshow("mask", mask)
    cv2.imshow("detect", result)

    if flame_pixels > 500:
        print("FLAME detected!")

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
