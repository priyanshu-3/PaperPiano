#!/usr/bin/env python3
"""
Test script to verify Paper Piano setup
"""

import sys

def test_imports():
    """Test if all required packages are installed"""
    print("Testing package imports...")
    print("-" * 50)
    
    packages = {
        'cv2': 'opencv-python',
        'mediapipe': 'mediapipe',
        'numpy': 'numpy',
        'pygame': 'pygame'
    }
    
    all_good = True
    
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"✓ {package:20s} - OK")
        except ImportError:
            print(f"✗ {package:20s} - MISSING")
            all_good = False
    
    print("-" * 50)
    return all_good

def test_webcam():
    """Test if webcam is accessible"""
    print("\nTesting webcam access...")
    print("-" * 50)
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                h, w = frame.shape[:2]
                print(f"✓ Webcam is accessible")
                print(f"  Resolution: {w}x{h}")
                cap.release()
                return True
            else:
                print("✗ Webcam opened but cannot read frames")
                cap.release()
                return False
        else:
            print("✗ Cannot open webcam")
            print("  Tip: Check if another app is using the camera")
            return False
    except Exception as e:
        print(f"✗ Error accessing webcam: {e}")
        return False
    finally:
        print("-" * 50)

def test_sounds():
    """Test if sound files exist"""
    print("\nTesting sound files...")
    print("-" * 50)
    
    import os
    
    sounds_dir = 'sounds'
    notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C5']
    
    if not os.path.exists(sounds_dir):
        print(f"✗ Sound directory '{sounds_dir}' not found")
        print("  Run: python generate_sounds.py")
        print("-" * 50)
        return False
    
    all_found = True
    for note in notes:
        filepath = os.path.join(sounds_dir, f'{note}.wav')
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            print(f"✓ {note:3s}.wav - {size:,} bytes")
        else:
            print(f"✗ {note:3s}.wav - MISSING")
            all_found = False
    
    if not all_found:
        print("\n  Run: python generate_sounds.py")
    
    print("-" * 50)
    return all_found

def test_pygame_audio():
    """Test if pygame can initialize audio"""
    print("\nTesting audio system...")
    print("-" * 50)
    
    try:
        import pygame
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        print("✓ Audio system initialized successfully")
        pygame.mixer.quit()
        print("-" * 50)
        return True
    except Exception as e:
        print(f"✗ Audio system error: {e}")
        print("-" * 50)
        return False

def main():
    print("=" * 50)
    print("PAPER PIANO - Setup Verification")
    print("=" * 50)
    print()
    
    results = []
    
    # Test 1: Package imports
    results.append(("Packages", test_imports()))
    
    # Test 2: Webcam
    results.append(("Webcam", test_webcam()))
    
    # Test 3: Sound files
    results.append(("Sound Files", test_sounds()))
    
    # Test 4: Audio system
    results.append(("Audio System", test_pygame_audio()))
    
    # Summary
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    all_passed = True
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{name:20s}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 50)
    
    if all_passed:
        print("\n🎉 All tests passed! You're ready to run Paper Piano!")
        print("\nNext steps:")
        print("  1. Prepare your paper piano (or run: python create_piano_template.py)")
        print("  2. Run: python paper_piano.py")
        print("  3. Calibrate by clicking 4 corners")
        print("  4. Play music! 🎹")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Install packages: pip install -r requirements.txt")
        print("  - Generate sounds: python generate_sounds.py")
        print("  - Check webcam permissions in System Settings")
        return 1

if __name__ == "__main__":
    sys.exit(main())

