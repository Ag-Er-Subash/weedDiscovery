import cv2


class IPCamera:
    def __init__(self, ip_address):
        self.url = f"http://{ip_address}:8080/video"

        self.cap = cv2.VideoCapture(self.url)

        if not self.cap.isOpened():
            raise RuntimeError(
                f"Cannot connect to {self.url}"
            )

    def read(self):
        return self.cap.read()

    def release(self):
        self.cap.release()