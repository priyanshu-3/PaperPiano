import cv2
import mediapipe as mp
import numpy as np
import pygame
import os
import time

class PaperPiano:
    def __init__(self):
        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # Initialize Pygame for audio
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        
        # Piano notes for one octave (C4 to C5)
        self.notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C5']
        self.note_colors = [
            (255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255),
            (255, 255, 255), (255, 255, 255), (255, 255, 255), (255, 255, 255)
        ]
        
        # Load or generate piano sounds
        self.sounds = {}
        self.load_sounds()
        
        # Piano key regions (to be defined by user)
        self.key_regions = []
        self.paper_corners = []
        self.calibrated = False
        
        # Debouncing mechanism
        self.last_played = {}
        self.debounce_time = 0.3  # seconds
        
        # State tracking
        self.key_pressed = [False] * 8
        
    def load_sounds(self):
        """Load piano note audio files"""
        sounds_dir = 'sounds'
        if not os.path.exists(sounds_dir):
            print(f"Creating {sounds_dir} directory...")
            os.makedirs(sounds_dir)
            print(f"Please run 'python generate_sounds.py' to create piano sounds")
            return
        
        for note in self.notes:
            sound_file = os.path.join(sounds_dir, f'{note}.wav')
            if os.path.exists(sound_file):
                self.sounds[note] = pygame.mixer.Sound(sound_file)
                self.sounds[note].set_volume(0.8)
            else:
                print(f"Warning: {sound_file} not found")
    
    def setup_calibration(self, frame):
        """Display instructions for calibration"""
        h, w = frame.shape[:2]
        overlay = frame.copy()
        
        # Draw semi-transparent overlay
        cv2.rectangle(overlay, (0, 0), (w, 120), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        instructions = [
            "CALIBRATION MODE:",
            "Click on the 4 corners of your paper piano",
            "Order: Top-Left, Top-Right, Bottom-Right, Bottom-Left",
            f"Corners marked: {len(self.paper_corners)}/4"
        ]
        
        y_offset = 20
        for i, text in enumerate(instructions):
            cv2.putText(frame, text, (10, y_offset + i*25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Draw marked corners
        for i, corner in enumerate(self.paper_corners):
            cv2.circle(frame, corner, 10, (0, 255, 0), -1)
            cv2.putText(frame, str(i+1), (corner[0]+15, corner[1]), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        return frame
    
    def mouse_callback(self, event, x, y, flags, param):
        """Handle mouse clicks for calibration"""
        if event == cv2.EVENT_LBUTTONDOWN and len(self.paper_corners) < 4:
            self.paper_corners.append((x, y))
            
            if len(self.paper_corners) == 4:
                self.create_key_regions()
                self.calibrated = True
                print("Calibration complete! Piano is ready to play.")
    
    def create_key_regions(self):
        """Create 8 piano key regions from paper corners"""
        if len(self.paper_corners) != 4:
            return
        
        # Order: TL, TR, BR, BL
        tl, tr, br, bl = self.paper_corners
        
        # Divide the width into 8 equal parts for 8 keys
        self.key_regions = []
        for i in range(8):
            # Calculate key boundaries
            x_ratio_left = i / 8.0
            x_ratio_right = (i + 1) / 8.0
            
            # Top left and right points of this key
            top_left = (
                int(tl[0] + (tr[0] - tl[0]) * x_ratio_left),
                int(tl[1] + (tr[1] - tl[1]) * x_ratio_left)
            )
            top_right = (
                int(tl[0] + (tr[0] - tl[0]) * x_ratio_right),
                int(tl[1] + (tr[1] - tl[1]) * x_ratio_right)
            )
            
            # Bottom left and right points of this key
            bottom_left = (
                int(bl[0] + (br[0] - bl[0]) * x_ratio_left),
                int(bl[1] + (br[1] - bl[1]) * x_ratio_left)
            )
            bottom_right = (
                int(bl[0] + (br[0] - bl[0]) * x_ratio_right),
                int(bl[1] + (br[1] - bl[1]) * x_ratio_right)
            )
            
            # Store as numpy array for point-in-polygon test
            key_polygon = np.array([top_left, top_right, bottom_right, bottom_left], np.int32)
            self.key_regions.append(key_polygon)
    
    def draw_piano_overlay(self, frame):
        """Draw piano keys on the frame"""
        if not self.calibrated:
            return frame
        
        for i, key_region in enumerate(self.key_regions):
            # Change color if key is pressed
            if self.key_pressed[i]:
                # Draw filled polygon when pressed
                overlay = frame.copy()
                cv2.fillPoly(overlay, [key_region], (0, 255, 0))
                cv2.addWeighted(overlay, 0.4, frame, 0.6, 0, frame)
                # Draw green outline
                cv2.polylines(frame, [key_region], True, (0, 255, 0), 3)
            else:
                # Draw blue outline when not pressed
                cv2.polylines(frame, [key_region], True, (255, 0, 0), 2)
            
            # Draw note label
            center = np.mean(key_region, axis=0).astype(int)
            cv2.putText(frame, self.notes[i], (center[0]-10, center[1]+10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        
        return frame
    
    def is_point_in_polygon(self, point, polygon):
        """Check if a point is inside a polygon using cv2"""
        result = cv2.pointPolygonTest(polygon, point, False)
        return result >= 0
    
    def process_hand(self, frame, hand_landmarks):
        """Process hand landmarks and detect key presses"""
        if not self.calibrated:
            return frame
        
        h, w, c = frame.shape
        
        # Define all 5 fingertip landmarks
        # MediaPipe hand landmarks: Thumb=4, Index=8, Middle=12, Ring=16, Pinky=20
        fingertip_indices = [4, 8, 12, 16, 20]
        fingertip_names = ['Thumb', 'Index', 'Middle', 'Ring', 'Pinky']
        fingertip_colors = [
            (255, 0, 255),    # Magenta for thumb
            (255, 0, 255),    # Magenta for index
            (0, 255, 255),    # Cyan for middle
            (255, 255, 0),    # Yellow for ring
            (0, 255, 0)       # Green for pinky
        ]
        
        # Reset all keys to not pressed initially
        current_time = time.time()
        keys_currently_pressed = [False] * len(self.key_regions)
        
        # Check each fingertip
        for finger_idx, (landmark_idx, finger_name, color) in enumerate(zip(fingertip_indices, fingertip_names, fingertip_colors)):
            fingertip = hand_landmarks.landmark[landmark_idx]
            finger_x = int(fingertip.x * w)
            finger_y = int(fingertip.y * h)
            
            # Draw fingertip with unique color
            cv2.circle(frame, (finger_x, finger_y), 12, color, -1)
            cv2.circle(frame, (finger_x, finger_y), 15, (255, 255, 255), 2)
            
            # Check which key (if any) this finger is touching
            for i, key_region in enumerate(self.key_regions):
                if self.is_point_in_polygon((finger_x, finger_y), key_region):
                    keys_currently_pressed[i] = True
                    
                    # Play sound with debouncing
                    note = self.notes[i]
                    if note in self.sounds:
                        if note not in self.last_played or \
                           (current_time - self.last_played[note]) > self.debounce_time:
                            self.sounds[note].play()
                            self.last_played[note] = current_time
                            print(f"Playing note: {note} (with {finger_name})")
        
        # Update key pressed states
        self.key_pressed = keys_currently_pressed
        
        return frame
    
    def run(self):
        """Main loop"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open webcam")
            return
        
        # Set higher resolution for better detection
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        cv2.namedWindow('Paper Piano')
        cv2.setMouseCallback('Paper Piano', self.mouse_callback)
        
        print("=" * 60)
        print("PAPER PIANO - Webcam-based Piano Player")
        print("=" * 60)
        print("\nInstructions:")
        print("1. Place your paper piano in view of the webcam")
        print("2. Click on the 4 corners to calibrate (TL, TR, BR, BL)")
        print("3. Use ALL 5 FINGERS to play notes and chords!")
        print("4. Press 'r' to recalibrate")
        print("5. Press 'q' to quit")
        print("=" * 60)
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Convert to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb_frame)
            
            # Show calibration instructions if not calibrated
            if not self.calibrated:
                frame = self.setup_calibration(frame)
            else:
                # Draw piano overlay
                frame = self.draw_piano_overlay(frame)
                
                # Process hand landmarks
                if results.multi_hand_landmarks:
                    for hand_landmarks in results.multi_hand_landmarks:
                        # Draw hand landmarks
                        self.mp_draw.draw_landmarks(
                            frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                        
                        # Process hand for key detection
                        frame = self.process_hand(frame, hand_landmarks)
                else:
                    # Reset key pressed states when no hand detected
                    self.key_pressed = [False] * 8
            
            # Display FPS
            cv2.putText(frame, "Press 'q' to quit, 'r' to recalibrate", 
                       (10, frame.shape[0] - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            cv2.imshow('Paper Piano', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('r'):
                # Reset calibration
                self.paper_corners = []
                self.key_regions = []
                self.calibrated = False
                self.key_pressed = [False] * 8
                print("Recalibrating... Click on 4 corners again")
        
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    piano = PaperPiano()
    piano.run()

