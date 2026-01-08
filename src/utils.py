import cv2


def calculate_distance(point1, point2):
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5

def draw_circle(image, center, radius, color, thickness=2):
    return cv2.circle(image, center, radius, color, thickness)

def draw_rectangle(image, top_left, bottom_right, color, thickness=2):
    return cv2.rectangle(image, top_left, bottom_right, color, thickness)

def get_state(distance, threshold_warning, threshold_danger):
    if distance < threshold_danger:
        return "DANGER"
    elif distance < threshold_warning:
        return "WARNING"
    else:
        return "SAFE"