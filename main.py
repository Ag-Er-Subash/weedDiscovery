import cv2

from src.perception.ip_camera import IPCamera
from src.segmentation.segment import VegetationSegmentation
from tools.hsv_tuner import HSVTuner
from src.detection.plant_detector import PlantDetector



PHONE_IP = "192.168.1.68:8080"


def main():

    camera = IPCamera(PHONE_IP)
    segmenter = VegetationSegmentation()
    tuner = HSVTuner()
    detector = PlantDetector(min_area=200)


    while True:

        ret, frame = camera.read()

        if not ret:
            print("Frame not received.")
            break

        lower, upper = tuner.get_values()

        mask = segmenter.process(
            frame,
            lower,
            upper
        )


        cv2.imshow(
            "WeedDiscovery",
            frame
        )

        cv2.imshow(
            "Vegetation Mask",
            mask
        )


        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
