import cv2
import numpy as np


def nothing(x):
    pass


# Open camera
PHONE_IP = "192.168.1.68:8080/video"
cap = cv2.VideoCapture(PHONE_IP)
if not cap.isOpened():
    print("Cannot connect to camera")
    exit()

print("Camera connected")


# Create window
cv2.namedWindow("HSV Tuner")


# Create sliders
cv2.createTrackbar("H min", "HSV Tuner", 35, 179, nothing)
cv2.createTrackbar("H max", "HSV Tuner", 85, 179, nothing)

cv2.createTrackbar("S min", "HSV Tuner", 40, 255, nothing)
cv2.createTrackbar("S max", "HSV Tuner", 255, 255, nothing)

cv2.createTrackbar("V min", "HSV Tuner", 40, 255, nothing)
cv2.createTrackbar("V max", "HSV Tuner", 255, 255, nothing)


while True:

    ret, frame = cap.read()

    if not ret:
        break


    hsv = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2HSV
    )


    # Read slider values

    h_min = cv2.getTrackbarPos(
        "H min",
        "HSV Tuner"
    )

    h_max = cv2.getTrackbarPos(
        "H max",
        "HSV Tuner"
    )

    s_min = cv2.getTrackbarPos(
        "S min",
        "HSV Tuner"
    )

    s_max = cv2.getTrackbarPos(
        "S max",
        "HSV Tuner"
    )

    v_min = cv2.getTrackbarPos(
        "V min",
        "HSV Tuner"
    )

    v_max = cv2.getTrackbarPos(
        "V max",
        "HSV Tuner"
    )


    lower = np.array(
        [h_min, s_min, v_min]
    )

    upper = np.array(
        [h_max, s_max, v_max]
    )


    mask = cv2.inRange(
        hsv,
        lower,
        upper
    )


    cv2.imshow(
        "Original",
        frame
    )

    cv2.imshow(
        "HSV Tuner",
        mask
    )


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()