import cv2
import serial
import numpy as np 

class Viewer:
    def __init__(self, port):
        self.ser = serial.Serial(port, 115200, timeout=2)
        #self.cap = cv2.VideoCapture(0)
        cv2.namedWindow("Viewer", cv2.WINDOW_NORMAL)
        #Change it to 640×480 for 32x24<-- pixels 
        #numpy is rows first: reshape(24,32)
        #cv2.resize is: (640, 480)  
        cv2.resizeWindow("Viewer", 1280, 720)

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
            if frame is not None and frame.size > 0:
                continue
    
            cv2.imshow("Viewer",frame) 
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break


if __name__ == "__main__":
    viewer = Viewer("/dev/ttyACM0") #STM32 is under ACM0 on linux 
    viewer.run()
