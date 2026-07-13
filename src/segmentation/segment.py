import cv2
import numpy as np


class VegetationSegmentation:

    def __init__(self):

        self.lower_green = np.array(
            [35, 40, 40]
        )

        self.upper_green = np.array(
            [85, 255, 255]
        )


    def process(self, frame, lower_green=None, upper_green=None):

        if lower_green is None:
            lower_green = self.lower_green

        if upper_green is None:
            upper_green = self.upper_green

        hsv = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2HSV
        )

        mask = cv2.inRange(
            hsv,
            lower_green,
            upper_green
    )

        kernel = np.ones(
                (5, 5),
                np.uint8
            )

        mask = cv2.morphologyEx(
                mask,
                cv2.MORPH_OPEN,
                kernel
            )

        return mask