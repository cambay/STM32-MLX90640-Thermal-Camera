import cv2
import serial
import numpy as np 

class Viewer:
    def __init__(self, port):
        self.ser = serial.Serial(port, 921600, timeout=1)
        cv2.namedWindow("Viewer", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Viewer", 640, 480)
        self.flip_h = False #mirror
        self.flip_v = False #flip 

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

            low, high = frame.min(), max(frame.max(), np.median(frame) + 6)
            normalize = np.interp(frame, [low, high], [0, 255]).round().astype(np.uint8)
            infr = cv2.applyColorMap(normalize, cv2.COLORMAP_INFERNO)
            resized_img = cv2.resize(infr, (640, 480), interpolation=cv2.INTER_CUBIC)

            if self.flip_h:
                resized_img = cv2.flip(resized_img, 1)
            if self.flip_v:
                resized_img = cv2.flip(resized_img, 0)
            cv2.imshow("Viewer",resized_img) 

            key = cv2.waitKey(1) & 0xFF
            #mirror pic
            if key == ord("h"): 
                self.flip_h = not self.flip_h
            #flip it vertically 
            elif key == ord("v"):  
                self.flip_v = not self.flip_v
            elif key == ord("q"):
                break


if __name__ == "__main__":
    viewer = Viewer("/dev/ttyACM0") #STM32 is under ACM0 on linux 
    viewer.run()
