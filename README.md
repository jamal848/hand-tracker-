# Hand Tracker Prototype

This project is a real-time hand tracking application that utilizes a camera feed to detect the position of the user's hand and provide visual feedback based on its proximity to a virtual object on the screen. The application is designed to trigger warnings when the hand approaches a specified boundary, enhancing user interaction with virtual environments.

## Features

- Real-time hand detection and tracking using classical computer vision techniques.
- Visual state feedback overlay indicating the current state: SAFE, WARNING, DANGER.
- On-screen warning "DANGER DANGER" when the hand reaches a specified boundary.
- Optimized for at least 8 FPS on CPU-only execution.

## Project Structure

```
hand-tracker-prototype
├── src
│   ├── main.py            # Entry point of the application
│   ├── hand_tracker.py     # Hand tracking logic
│   ├── detector.py         # Hand detection functions
│   ├── visualizer.py       # Visual feedback overlay
│   ├── utils.py            # Utility functions
│   └── models
│       └── README.md       # Documentation for custom models
├── tests
│   └── test_hand_tracker.py # Unit tests for hand tracking
├── scripts
│   └── run.sh              # Script to run the application
├── requirements.txt        # Project dependencies
├── .gitignore              # Files to ignore in version control
└── README.md               # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd hand-tracker-prototype
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command:
```
bash scripts/run.sh
```

Ensure that your camera is connected and accessible by the application.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.