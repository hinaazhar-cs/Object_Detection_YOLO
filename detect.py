from ultralytics import YOLO
import cv2

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Ask for image path
image_path = input("Enter image path: ")

# Run object detection
results = model(image_path)

for result in results:
    # Draw bounding boxes
    annotated_frame = result.plot()

    # Save output image
    cv2.imwrite("detected_output.jpg", annotated_frame)

    # Print detected objects
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]

        print(
            f"Detected: {class_name} "
            f"| Confidence: {confidence * 100:.2f}%"
        )

print("\nDetection completed successfully!")
print("Output saved as detected_output.jpg")