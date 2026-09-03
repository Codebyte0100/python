# python
# 🎨 Camera Painter

Camera Painter is a Python-based drawing application that lets you draw on the screen using your **hand movements in front of a camera**.

Instead of using a mouse or a physical drawing tool, you can use your hand as a virtual brush. The camera detects your hand movement and turns it into drawings on the screen.

## ✨ Features

* 🖐️ Draw using hand movements
* 📷 Uses your webcam to track your hand
* 🎨 Simple and interactive painting experience
* 🖱️ No need to use a mouse for drawing
* 💾 Easy to run and modify
* 🐍 Built completely with Python

## 🛠️ Technologies Used

* **Python**
* **OpenCV** – for camera input and image processing
* **MediaPipe** – for hand tracking
* **NumPy** – for handling image/array operations

## 📂 Project Structure

```text
Camera-Painter/
│
├── camera_painter.py
├── README.md
└── requirements.txt
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Camera-Painter.git
```

### 2. Open the project folder

```bash
cd Camera-Painter
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

Or install them manually:

```bash
pip install opencv-python mediapipe numpy
```

### 4. Run the program

```bash
python camera_painter.py
```

Make sure your **webcam is connected and accessible**.

## 🎯 How It Works

The program takes input from the webcam and uses hand tracking to detect the position of your hand.

The detected hand position is then used as a virtual drawing point. As you move your hand, the program follows the movement and creates a line on the screen.

So basically:

```text
Webcam
   ↓
Hand Detection
   ↓
Track Hand Movement
   ↓
Convert Movement into Coordinates
   ↓
Draw on Screen
```

## 📸 Demo

Add a screenshot or GIF of your project here.

For example:

```markdown
![Camera Painter Demo](demo.png)
```

## 🔮 Future Improvements

I plan to improve this project by adding more features, such as:

* Different brush sizes
* Multiple colors
* Eraser
* Clear canvas option
* Save drawings as images
* Better hand gesture controls
* More accurate hand tracking
* User-friendly GUI

## 📚 What I Learned

While building this project, I learned how to work with:

* Python
* OpenCV
* Computer vision
* Hand tracking
* Real-time camera input
* Basic image processing
* Working with Python libraries

This project is also a step toward my goal of building more advanced **AI and computer-vision based applications**.

## 🤝 Contributing

If you have an idea that can improve this project, feel free to fork the repository, make your changes, and create a pull request.

## 📄 License

This project is open-source and available for learning and personal use.

---

**Made with Python 🐍 and a webcam 📷**
