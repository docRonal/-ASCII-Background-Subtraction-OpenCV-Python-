# -ASCII-Background-Subtraction-OpenCV-Python-
Real-time motion detection with OpenCV rendered as ASCII art inside a GUI window. The project captures webcam video, extracts moving objects using background subtraction (MOG2 / KNN), converts the motion mask to ASCII characters, and displays the result in an OpenCV viewer. Retro computer-vision effect without terminal output.

===============================================================================================

✨ Features

✅ Real-time webcam video capture

✅ Motion detection using background subtraction (MOG2 / KNN)

✅ Converts motion mask into ASCII characters

✅ Displays ASCII output in an OpenCV window (not terminal)

✅ NumPy-optimized pixel-to-ASCII mapping

✅ Press q or Esc to exit

===============================================================================================


🛠️ Technologies Used
Library	Purpose
Python	Main language
OpenCV	Camera input, vision algorithms
NumPy	Efficient pixel processing & ASCII mapping


===============================================================================================




🧠 How It Works

Capture a frame from the webcam

Apply a background subtraction algorithm (MOG2 / KNN)

Downscale the mask for readability (e.g., 80×40 grid)

Map pixel intensities → ASCII characters

Draw ASCII text on a black canvas and display via OpenCV imshow

===============================================================================================

