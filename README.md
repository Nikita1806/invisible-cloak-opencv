# 🧙‍♂️ Invisible Cloak using OpenCV

A computer vision project that recreates the "invisibility cloak" effect using Python and OpenCV — inspired by Harry Potter, built with color detection and background substitution.

## 🎯 How It Works

1. Capture a clean background frame (no person in view)
2. Convert each live frame to HSV color space
3. Detect a specific color (the "cloak") using color masking
4. Clean the mask using morphological operations
5. Replace the cloak-colored pixels with the pre-captured background
6. Result: the cloak appears to make objects disappear in real time

## 🛠️ Tech Stack

- Python
- OpenCV
- NumPy

## 🚀 Setup & Usage

```bash
git clone https://github.com/Nikita1806/invisible-cloak-opencv.git
cd invisible-cloak-opencv
pip install -r requirements.txt
python cloak.py
```

- Stay out of frame for the first few seconds (background capture)
- Step into frame holding a solid blue (or red) cloth
- Press `q` to quit


## 💡 What I Learned

- Color space conversion (BGR → HSV) and why it's better for color detection than RGB
- Image masking and morphological operations (opening, dilation) to reduce noise
- Real-time frame processing with OpenCV

## 📄 License

This project is licensed under the MIT License.