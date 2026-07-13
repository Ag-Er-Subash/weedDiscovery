import cv2
import numpy as np
from src.perception.ip_camera import IPCamera
from src.segmentation.segment import VegetationSegmentation

def nothing(x):
    pass

PHONE_IP = "192.168.1.68:8080"


def main():

    camera = IPCamera(PHONE_IP)
    segmenter = VegetationSegmentation()

    cv2.namedWindow("HSV Controls")

    cv2.createTrackbar("H Min", "HSV Controls", 35, 179, nothing)
    cv2.createTrackbar("H Max", "HSV Controls", 85, 179, nothing)

    cv2.createTrackbar("S Min", "HSV Controls", 40, 255, nothing)
    cv2.createTrackbar("S Max", "HSV Controls", 255, 255, nothing)

    cv2.createTrackbar("V Min", "HSV Controls", 40, 255, nothing)
    cv2.createTrackbar("V Max", "HSV Controls", 255, 255, nothing)

    while True:

        ret, frame = camera.read()

        if not ret:
            print("Frame not received.")
            break

        h_min = cv2.getTrackbarPos("H Min", "HSV Controls")
        h_max = cv2.getTrackbarPos("H Max", "HSV Controls")

        s_min = cv2.getTrackbarPos("S Min", "HSV Controls")
        s_max = cv2.getTrackbarPos("S Max", "HSV Controls")

        v_min = cv2.getTrackbarPos("V Min", "HSV Controls")
        v_max = cv2.getTrackbarPos("V Max", "HSV Controls")

        lower = np.array([h_min, s_min, v_min])
        upper = np.array([h_max, s_max, v_max])

        mask = segmenter.process(frame, lower, upper)

        cv2.imshow("WeedDiscovery", frame)
        cv2.imshow("Vegetation Mask", mask)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
