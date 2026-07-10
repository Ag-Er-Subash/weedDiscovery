import cv2
from src.perception.ip_camera import IPCamera
from src.segmentation.segment import VegetationSegmentation


PHONE_IP = "192.168.1.68:8080"


def main():

    camera = IPCamera(PHONE_IP)
    segmenter = VegetationSegmentation()

    while True:

        ret, frame = camera.read()

        if not ret:
            print("Frame not received.")
            break

        mask = segmenter.process(frame)

        cv2.imshow("WeedDiscovery", frame)
        cv2.imshow("Vegetation Mask", mask)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
