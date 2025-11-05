from __future__ import print_function
import cv2 as cv
import argparse

import numpy as np

chars = np.array(list(" .:-=+*#%@█"))


def mask_to_ascii_image(mask):
    small = cv.resize(mask, (80, 40))

    scaled = (small / 255 * (len(chars) - 1)).astype(np.int32)

    ascii_img = np.zeros((40 * 15, 80 * 10, 3), dtype=np.uint8)

    for y in range(scaled.shape[0]):
        for x in range(scaled.shape[1]):
            char = chars[scaled[y, x]]
            cv.putText(ascii_img, char, (x * 10, y * 15),
                       cv.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    return ascii_img


parser = argparse.ArgumentParser()
parser.add_argument('--algo', type=str, default='MOG2')
args = parser.parse_args()

backSub = cv.createBackgroundSubtractorMOG2() if args.algo == "MOG2" \
    else cv.createBackgroundSubtractorKNN()

cap = cv.VideoCapture(0)
if not cap.isOpened():
    print("Camera error")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    fgMask = backSub.apply(frame)

    ascii_img = mask_to_ascii_image(fgMask)

    cv.imshow("Camera", frame)
    cv.imshow("ASCII Mask", ascii_img)  

    key = cv.waitKey(1)
    if key == ord('q') or key == 27:
        break

cap.release()
cv.destroyAllWindows()
