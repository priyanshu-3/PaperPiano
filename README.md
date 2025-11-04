# 📄🎹 Paper Piano - Webcam-based Interactive Piano

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10-red.svg)](https://mediapipe.dev/)

A unique computer vision project that transforms a hand-drawn piano on paper into a playable musical instrument using your webcam!

![Python](https://img.shields.io/badge/Python-Computer%20Vision-blue)
![Status](https://img.shields.io/badge/Status-Working-success)

## 🌟 What Makes This Project Different?

Unlike other virtual piano projects, this one:
- Uses a **physical paper** with drawn piano keys
- **Locks onto your paper** piano through webcam calibration
- Detects **all 5 fingertips** touching the paper keys in real-time
- Plays piano sounds based on which keys your fingers touch
- Supports **playing chords** with multiple fingers simultaneously!

## 🎯 Features

- ✅ Real-time hand tracking using MediaPipe
- ✅ **All 5 fingers detection** - play with your entire hand!
- ✅ **Multi-finger support** - play chords and multiple notes at once
- ✅ Unique color coding for each finger (visual feedback)
- ✅ Custom paper piano calibration
- ✅ 8 piano keys (one complete octave: C4 to C5)
- ✅ Visual feedback when keys are pressed
- ✅ Debouncing to prevent repeated key triggers
- ✅ Auto-generated realistic piano sounds

## 📋 Requirements

- Python 3.8+
- Webcam
- White paper with drawn piano keys
- Black marker to draw keys

## 🛠️ Installation

1. **Clone or navigate to the project directory:**
```bash
cd /Users/priyanshumehra/Desktop/sample
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Generate piano sounds:**
```bash
python generate_sounds.py
```

This will create a `sounds/` folder with 8 piano note WAV files (C, D, E, F, G, A, B, C5).

## 🎨 Preparing Your Paper Piano

1. Take a white A4 or letter-size paper
2. Draw a rectangle to represent your piano
3. Divide it into **8 equal vertical sections** (keys)
4. Label them: **C, D, E, F, G, A, B, C** (optional)
5. Make the keys clearly visible with a black marker

Example layout:
```
+----+----+----+----+----+----+----+----+
| C  | D  | E  | F  | G  | A  | B  | C  |
|    |    |    |    |    |    |    |    |
+----+----+----+----+----+----+----+----+
```

**Tips:**
- Use a thick black marker for clear boundaries
- Keep the paper flat and well-lit
- White background works best for detection

## 🚀 Usage

1. **Run the application:**
```bash
python paper_piano.py
```

2. **Calibrate your paper piano:**
   - Position your paper piano in front of the webcam
   - Click on the **4 corners** of your paper piano in this order:
     1. Top-Left
     2. Top-Right
     3. Bottom-Right
     4. Bottom-Left
   - The system will automatically divide your paper into 8 keys

3. **Play the piano:**
   - Use **all 5 fingers** to touch keys on the paper
   - Each fingertip is tracked with a unique color:
     - 🟣 Magenta: Thumb & Index
     - 🟦 Cyan: Middle finger
     - 🟡 Yellow: Ring finger
     - 🟢 Green: Pinky
   - Play single notes or **chords** by using multiple fingers!
   - Visual feedback shows which keys are pressed (green highlight)

4. **Controls:**
   - `q` - Quit the application
   - `r` - Recalibrate (re-mark the 4 corners)

## 🎮 How It Works

### Technical Overview

1. **Video Capture:** OpenCV captures webcam feed
2. **Hand Tracking:** MediaPipe detects hand landmarks (21 points)
3. **Fingertip Detection:** Tracks all 5 fingertips (landmarks #4, #8, #12, #16, #20)
4. **Calibration:** User defines piano boundaries by clicking corners
5. **Key Mapping:** Divides the paper into 8 equal key regions
6. **Collision Detection:** Checks if any fingertip is within any key region
7. **Multi-finger Support:** Allows multiple keys to be pressed simultaneously
8. **Audio Playback:** Plays corresponding piano notes using pygame
9. **Debouncing:** Prevents rapid repeated triggers (0.3s cooldown)

### Key Technologies

- **OpenCV**: Video capture and image processing
- **MediaPipe**: Real-time hand tracking and landmark detection
- **NumPy**: Mathematical operations and audio generation
- **Pygame**: Audio playback system
- **ADSR Synthesis**: Realistic piano sound generation

## 📁 Project Structure

```
sample/
├── paper_piano.py          # Main application
├── generate_sounds.py      # Piano sound generator
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── sounds/                # Generated piano notes (created by generate_sounds.py)
    ├── C.wav
    ├── D.wav
    ├── E.wav
    ├── F.wav
    ├── G.wav
    ├── A.wav
    ├── B.wav
    └── C5.wav
```

## 🔧 Troubleshooting

### Webcam not detected
- Check if your webcam is connected and working
- Try changing the camera index in `paper_piano.py`:
  ```python
  cap = cv2.VideoCapture(1)  # Try 1 instead of 0
  ```

### Hand not detected
- Ensure good lighting conditions
- Keep your hand in the camera's view
- Reduce background clutter
- Try adjusting the confidence threshold in the code

### Keys not responding
- Make sure calibration was done correctly (4 corners clicked in order)
- Check if the `sounds/` folder exists with WAV files
- Verify your finger is clearly visible in the camera
- Try recalibrating by pressing `r`

### Sound issues
- Ensure audio drivers are working
- Check system volume
- Verify WAV files were generated correctly
- Try regenerating sounds: `python generate_sounds.py`

## 🎓 Learning Points

This project demonstrates:
- Computer vision techniques
- Hand tracking and gesture recognition
- Polygon point detection algorithms
- Real-time audio synthesis
- User interface design for calibration
- Debouncing and state management

## 🚀 Future Enhancements

Possible improvements:
- [ ] Support for multiple octaves
- [ ] Black keys (sharps and flats)
- [ ] Recording and playback functionality
- [ ] Different instrument sounds
- [x] ~~Multi-finger detection (play chords)~~ ✅ **IMPLEMENTED!**
- [ ] Auto-detection of paper using ArUco markers
- [ ] Visual sheet music display
- [ ] MIDI output support
- [ ] Velocity sensitivity based on finger speed
- [ ] Save and load custom key mappings

## 📝 Notes

- Works best in well-lit environments
- Keep the paper flat and avoid shadows
- Optimal distance: 30-50cm from webcam
- The mirror effect is enabled for natural interaction

## 🤝 Contributing

Contributions are welcome! Whether it's bug reports, feature requests, or code contributions, we appreciate your help in making Paper Piano better.

Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on:
- How to report bugs
- How to suggest features
- Code style guidelines
- Pull request process

## 🙏 Credits

Created with:
- OpenCV for computer vision
- Google MediaPipe for hand tracking
- Pygame for audio
- NumPy for sound synthesis

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Free to use, modify, and distribute for personal and educational purposes.

## ⭐ Support

If you find this project useful:
- Give it a ⭐ on GitHub
- Share it with others
- Contribute to make it better!

---

**Enjoy playing your paper piano! 🎹✨**

For any issues or questions, please open an issue on GitHub or check out the [Contributing Guidelines](CONTRIBUTING.md).

