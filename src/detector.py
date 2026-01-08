import cv2
import numpy as np


def detect_hand_contours(frame, lower_color, upper_color):
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv_frame, lower_color, upper_color)
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    if contours:
        largest_contour = max(contours, key=cv2.contourArea)
        return largest_contour
    return None

def calculate_distance_to_boundary(hand_contour, boundary_center, boundary_radius):
    if hand_contour is not None:
        moments = cv2.moments(hand_contour)
        if moments['m00'] != 0:
            hand_center = (int(moments['m10'] / moments['m00']), int(moments['m01'] / moments['m00']))
            distance = cv2.norm(np.array(hand_center) - np.array(boundary_center))
            return distance
    return float('inf')  # Return a large distance if no hand is detected

def is_hand_in_danger_zone(distance, boundary_radius):
    return distance < boundary_radius