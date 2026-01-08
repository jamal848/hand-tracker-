import cv2
import numpy as np
from hand_tracker import HandTracker
from visualizer import Visualizer

def main():
    # Initialize camera feed
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    # Initialize hand tracker and visualizer
    hand_tracker = HandTracker()

    # Provide camera frame size to Visualizer (avoid missing-argument TypeError)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    visualizer = Visualizer(width=w, height=h)

    while True:
        # Read a frame from the camera
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
            break

        # Process the frame to detect and track the hand
        hand_position, state = hand_tracker.process_frame(frame)

        # Update the visual state overlay
        output_frame = visualizer.update(frame, hand_position, state)

        # Display the output frame
        cv2.imshow('Hand Tracker', output_frame)

        # Break the loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the camera and close windows
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()