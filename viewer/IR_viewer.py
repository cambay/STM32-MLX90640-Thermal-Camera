import cv2
import serial
import numpy as np 

class Viewer:
    def __init__(self, port):
        self.ser = serial.Serial(port, 115200, timeout=2)
        cv2.namedWindow("Viewer", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Viewer", 640, 480)

    def parse_IR(self): 
        MARKER = b'\xAA\x55\xAA\x55'
        self.ser.read_until(MARKER)
    
        data = self.ser.read(3072)
        if len(data) != 3072:
            return None
        return np.frombuffer(data, dtype=np.float32).reshape(24,32)
        
    def run(self):
        while True:
            frame = self.parse_IR()
            if frame is None:
                continue

            normalize = cv2.normalize(frame, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
            infr = cv2.applyColorMap(normalize, cv2.COLORMAP_INFERNO)
            resized_img = cv2.resize(infr, (640, 480), interpolation=cv2.INTER_CUBIC)
            cv2.imshow("Viewer",resized_img) 
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break


if __name__ == "__main__":
    viewer = Viewer("/dev/ttyACM0") #STM32 is under ACM0 on linux 
    viewer.run()
