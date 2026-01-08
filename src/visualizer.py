import cv2


class Visualizer:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.state = "SAFE"
        self.danger_zone_boundary = 100  # Example boundary in pixels

    def update_state(self, distance_to_boundary):
        if distance_to_boundary > self.danger_zone_boundary:
            self.state = "SAFE"
        elif distance_to_boundary > self.danger_zone_boundary / 2:
            self.state = "WARNING"
        else:
            self.state = "DANGER"

    def draw_overlay(self, frame, hand_position):
        if self.state == "DANGER":
            cv2.putText(frame, "DANGER DANGER", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.putText(frame, f"State: {self.state}", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        if hand_position is not None:
            cv2.circle(frame, hand_position, 10, (0, 255, 0), -1)  # Draw hand position
        return frame

    def update(self, frame, hand_position, state):
        self.state = state
        return self.draw_overlay(frame, hand_position)