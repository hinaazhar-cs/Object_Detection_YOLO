# Object Detection using YOLO

## Task 17 – AI Internship

This project implements an object detection system using a pretrained YOLOv8 model.

## Features

* Uses pretrained YOLOv8n model
* Detects multiple objects in an image
* Draws bounding boxes
* Displays object class names
* Shows confidence scores
* Saves the detected output image

## Technologies Used

* Python
* Ultralytics YOLO
* OpenCV

## Project Structure


Object_Detection_YOLO/
│── test.jpg
│── detected_output.jpg
│── detect.py
│── yolov8n.pt
│── README.md


## How to Run

Install the required libraries:


pip install ultralytics opencv-python


Run the detection program:


py -3.12 detect.py


Enter the image path when prompted:


Enter image path: test.jpg


## Example Detection

The model successfully detected:

* Cat – 47.73% confidence
* Dog – 36.86% confidence

The output image is saved as:


detected_output.jpg


## Model

The project uses the pretrained YOLOv8n model. The model performs object detection without requiring custom training.

## Conclusion

Task 17 was completed successfully by implementing a YOLO-based object detection system capable of detecting multiple objects and displaying their bounding boxes and confidence scores.
