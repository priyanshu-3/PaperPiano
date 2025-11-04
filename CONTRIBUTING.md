# Contributing to Paper Piano 🎹

Thank you for your interest in contributing to Paper Piano! This document provides guidelines and instructions for contributing to this project.

## 🌟 Ways to Contribute

- **Bug Reports**: Found a bug? Let us know!
- **Feature Requests**: Have an idea? Share it!
- **Code Contributions**: Fix bugs or add features
- **Documentation**: Improve docs, add examples, fix typos
- **Testing**: Test on different systems and report results
- **Spread the word**: Star the repo, share with others!

## 🐛 Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: How to recreate the bug
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**:
   - OS (macOS, Windows, Linux)
   - Python version
   - Webcam model
   - Package versions
6. **Screenshots/Videos**: If applicable
7. **Error Messages**: Full error traceback

### Example Bug Report:

```
**Bug**: Hand not detected in low light

**Steps to Reproduce**:
1. Run paper_piano.py in dim lighting
2. Place hand in view of webcam
3. No hand landmarks detected

**Expected**: Hand should be detected
**Actual**: No detection occurs

**Environment**: macOS 13.0, Python 3.9, Logitech C920 webcam
```

## 💡 Suggesting Features

Feature requests are welcome! Please include:

1. **Feature Description**: What you want to add
2. **Use Case**: Why it's useful
3. **Implementation Ideas**: How it might work (optional)
4. **Alternatives**: Other solutions you've considered

### Feature Ideas:

Some ideas for future enhancements:
- Multiple octaves support
- Black keys (sharps/flats)
- Recording and playback
- Different instrument sounds
- Multi-finger chord detection
- MIDI output
- Auto-calibration using ArUco markers
- Mobile app version

## 🔧 Development Setup

### 1. Fork & Clone

```bash
# Fork the repository on GitHub, then:
git clone https://github.com/YOUR_USERNAME/PaperPiano.git
cd PaperPiano
```

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
python generate_sounds.py
```

### 4. Make Your Changes

- Write clean, readable code
- Follow existing code style
- Add comments where necessary
- Test your changes thoroughly

### 5. Test Your Changes

```bash
# Run the setup test
python test_setup.py

# Run the main application
python paper_piano.py

# Test edge cases
# - Different lighting conditions
# - Different paper sizes
# - Different hand positions
# - Different webcam models
```

## 📝 Code Style Guidelines

### Python Code Style

- Follow [PEP 8](https://pep8.org/) style guide
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Maximum line length: 100 characters

### Example:

```python
def calculate_key_position(corner_points, key_index, total_keys=8):
    """
    Calculate the position of a piano key based on corner points.
    
    Args:
        corner_points (list): List of 4 corner coordinates
        key_index (int): Index of the key (0-7)
        total_keys (int): Total number of keys (default: 8)
    
    Returns:
        np.array: Polygon points for the key region
    """
    # Implementation here
    pass
```

## 🎯 Pull Request Process

### Before Submitting:

1. ✅ Code works on your machine
2. ✅ No new errors or warnings
3. ✅ Code follows style guidelines
4. ✅ Comments added where needed
5. ✅ README updated (if needed)
6. ✅ Tested with different scenarios

### Submitting:

1. **Push to Your Fork**:
```bash
git add .
git commit -m "Add: Brief description of changes"
git push origin feature/your-feature-name
```

2. **Create Pull Request**:
   - Go to your fork on GitHub
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template

3. **PR Description Should Include**:
   - What changes were made
   - Why the changes were needed
   - How to test the changes
   - Screenshots/videos (if applicable)
   - Related issues (if any)

### Example PR Description:

```markdown
## Changes
- Added support for multiple octaves
- Implemented octave switching with keyboard keys

## Why
Users requested ability to play more than one octave (#12)

## Testing
1. Run paper_piano.py
2. Calibrate normally
3. Press '1', '2', '3' to switch octaves
4. Test playing notes in different octaves

## Screenshots
[Add screenshots here]

Closes #12
```

## 🔍 Code Review Process

After submitting a PR:

1. Maintainer will review your code
2. Feedback may be provided
3. Make requested changes if needed
4. Once approved, PR will be merged
5. Your contribution will be credited!

## 📋 Commit Message Guidelines

Use clear, descriptive commit messages:

### Format:
```
Type: Brief description

Detailed explanation (if needed)
```

### Types:
- `Add:` - New feature
- `Fix:` - Bug fix
- `Update:` - Update existing feature
- `Refactor:` - Code refactoring
- `Docs:` - Documentation changes
- `Test:` - Add or update tests
- `Style:` - Code style changes

### Examples:
```
Add: Support for multiple octaves

Fix: Webcam not releasing properly on exit

Update: Improve finger detection accuracy

Docs: Add troubleshooting section to README
```

## 🧪 Testing Guidelines

When adding features or fixing bugs:

### Manual Testing:
- Test on your system
- Try different lighting conditions
- Test with different paper sizes
- Test edge cases
- Test error handling

### Report Test Results:
```markdown
Tested on:
- macOS 13.0 ✅
- Python 3.9.18 ✅
- Logitech C920 webcam ✅
- Built-in MacBook webcam ✅
- Dim lighting ✅
- Bright lighting ✅
- Different paper sizes ✅
```

## 🤝 Community Guidelines

- Be respectful and constructive
- Help others when you can
- Share your experiences
- Learn from feedback
- Have fun building together!

## 📞 Questions?

- **Open an Issue**: For bugs or feature requests
- **Discussions**: For questions and ideas
- **Email**: [Your contact if applicable]

## 🙏 Recognition

All contributors will be recognized in the project! Your contributions make Paper Piano better for everyone.

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

**Thank you for contributing to Paper Piano! 🎹✨**

Every contribution, no matter how small, is valuable and appreciated!

