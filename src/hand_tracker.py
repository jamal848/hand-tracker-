import cv2
import numpy as np


class HandTracker:
    def __init__(self, boundary_distance=100):
        self.boundary_distance = boundary_distance
        self.hand_position = None

    def process_frame(self, frame):
        # Detect hand position in the frame
        self.hand_position = self.detect_hand(frame)
        return self.hand_position, self.get_state()

    def detect_hand(self, frame):
        # Convert frame to HSV color space for better segmentation
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Define color range for skin detection
        lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        
        # Create a mask for skin color
        mask = cv2.inRange(hsv_frame, lower_skin, upper_skin)
        
        # Find contours in the mask
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Find the largest contour which is likely the hand
            largest_contour = max(contours, key=cv2.contourArea)
            # Get the centroid of the hand
            M = cv2.moments(largest_contour)
            if M["m00"] != 0:
                cX = int(M["m10"] / M["m00"])
                cY = int(M["m01"] / M["m00"])
                return (cX, cY)
        
        return None

    def is_danger(self):
        if self.hand_position is not None:
            x, y = self.hand_position
            # Check if the hand is within the danger boundary
            if x < self.boundary_distance:
                return True
        return False

    def get_state(self):
        if self.is_danger():
            return "DANGER"
        elif self.hand_position is not None:
            return "WARNING"
        return "SAFE"