import cv2
import numpy as np
import time

cap = cv2.VideoCapture(0)
time.sleep(2)

background = 0
for i in range(60):
    ret, background = cap.read()
background = np.flip(background, axis=1)

print("Background captured. Step into frame with your cloak now!")

while cap.isOpened():
    ret, img = cap.read()
    if not ret:
        break
    img = np.flip(img, axis=1)

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Blue color range (single range, no wraparound needed)
    lower_blue = np.array([94, 80, 2])
    upper_blue = np.array([126, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8))

    mask_inv = cv2.bitwise_not(mask)

    cloak_area = cv2.bitwise_and(background, background, mask=mask)
    rest_area = cv2.bitwise_and(img, img, mask=mask_inv)

    final_output = cv2.addWeighted(cloak_area, 1, rest_area, 1, 0)

    cv2.imshow("Invisible Cloak", final_output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()