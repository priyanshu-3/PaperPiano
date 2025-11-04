# 🚀 Quick Start Guide

Get your Paper Piano running in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

## Step 2: Generate Piano Sounds (30 seconds)

```bash
python generate_sounds.py
```

You should see:
```
Generating piano sounds...
==================================================
Generating C (261.63 Hz)...
  ✓ Saved: sounds/C.wav
...
==================================================
Successfully generated 8 piano notes!
```

## Step 3: Create or Print Piano Template (2 minutes)

**Option A - Generate a printable template:**
```bash
python create_piano_template.py
```
This creates `piano_template.png` that you can print.

**Option B - Draw your own:**
1. Take white paper
2. Draw a rectangle
3. Divide into 8 equal sections
4. Label: C, D, E, F, G, A, B, C

```
┌────┬────┬────┬────┬────┬────┬────┬────┐
│ C  │ D  │ E  │ F  │ G  │ A  │ B  │ C  │
│    │    │    │    │    │    │    │    │
└────┴────┴────┴────┴────┴────┴────┴────┘
```

## Step 4: Run the Application (30 seconds)

```bash
python paper_piano.py
```

## Step 5: Calibrate (30 seconds)

1. Hold your paper piano in front of webcam
2. Click the 4 corners in order:
   - ① Top-Left
   - ② Top-Right  
   - ③ Bottom-Right
   - ④ Bottom-Left

## Step 6: Play! 🎹

Point your **index finger** at the keys on paper and play music!

---

## Troubleshooting

**No sound?**
```bash
python generate_sounds.py  # Regenerate sounds
```

**Webcam not working?**
- Check if webcam is connected
- Close other apps using webcam
- Try running with camera permission

**Hand not detected?**
- Improve lighting
- Keep hand clearly visible
- Reduce background clutter

**Keys not responding?**
- Press `r` to recalibrate
- Make sure you clicked corners correctly
- Ensure paper is flat and visible

---

## Controls

| Key | Action |
|-----|--------|
| `q` | Quit application |
| `r` | Recalibrate piano |

---

## Need Help?

Check the full [README.md](README.md) for detailed documentation!

**Enjoy your Paper Piano! 🎹✨**

