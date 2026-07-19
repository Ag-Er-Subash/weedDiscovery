import cv2
import numpy as np


class HSVTuner:

    def __init__(self):

        self.window_name = "HSV Controls"

        cv2.namedWindow(self.window_name)

        cv2.createTrackbar(
            "H Min",
            self.window_name,
            35,
            179,
            self.nothing
        )

        cv2.createTrackbar(
            "H Max",
            self.window_name,
            85,
            179,
            self.nothing
        )

        cv2.createTrackbar(
            "S Min",
            self.window_name,
            40,
            255,
            self.nothing
        )

        cv2.createTrackbar(
            "S Max",
            self.window_name,
            255,
            255,
            self.nothing
        )

        cv2.createTrackbar(
            "V Min",
            self.window_name,
            40,
            255,
            self.nothing
        )

        cv2.createTrackbar(
            "V Max",
            self.window_name,
            255,
            255,
            self.nothing
        )


    def nothing(self, x):
        pass


    def get_values(self):

        h_min = cv2.getTrackbarPos(
            "H Min",
            self.window_name
        )

        h_max = cv2.getTrackbarPos(
            "H Max",
            self.window_name
        )

        s_min = cv2.getTrackbarPos(
            "S Min",
            self.window_name
        )

        s_max = cv2.getTrackbarPos(
            "S Max",
            self.window_name
        )

        v_min = cv2.getTrackbarPos(
            "V Min",
            self.window_name
        )

        v_max = cv2.getTrackbarPos(
            "V Max",
            self.window_name
        )


        lower = np.array(
            [h_min, s_min, v_min]
        )

        upper = np.array(
            [h_max, s_max, v_max]
        )


        return lower, upper