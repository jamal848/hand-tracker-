import unittest
from src.hand_tracker import HandTracker

class TestHandTracker(unittest.TestCase):

    def setUp(self):
        self.tracker = HandTracker()

    def test_hand_detection(self):
        # Simulate a frame with a hand and check if the hand is detected
        frame_with_hand = ...  # Load or create a test frame with a hand
        detected_hand = self.tracker.detect_hand(frame_with_hand)
        self.assertIsNotNone(detected_hand, "Hand should be detected in the frame")

    def test_hand_position(self):
        # Simulate a frame and check the position of the detected hand
        frame_with_hand = ...  # Load or create a test frame with a hand
        hand_position = self.tracker.get_hand_position(frame_with_hand)
        self.assertIsInstance(hand_position, tuple, "Hand position should be a tuple")
        self.assertEqual(len(hand_position), 2, "Hand position should have x and y coordinates")

    def test_boundary_detection(self):
        # Test if the hand position is correctly identified as within or outside the boundary
        boundary = 100  # Define a boundary for testing
        hand_position_safe = (50, 50)  # Example position within the boundary
        hand_position_danger = (150, 150)  # Example position outside the boundary
        
        self.assertTrue(self.tracker.is_safe(hand_position_safe, boundary), "Position should be safe")
        self.assertFalse(self.tracker.is_safe(hand_position_danger, boundary), "Position should be dangerous")

if __name__ == '__main__':
    unittest.main()