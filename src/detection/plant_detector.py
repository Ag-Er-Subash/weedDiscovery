import cv2


class PlantDetector:

    def __init__(self, min_area=50):
        self.min_area = min_area

    def detect(self, mask):

        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        plants = []

        for contour in contours:

            area = cv2.contourArea(contour)

            if area < self.min_area:
                continue

            plants.append(contour)

        return plants


