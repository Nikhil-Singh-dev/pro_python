import cv2
import pyttsx3
from ultralytics import YOLO

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed of speech

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLOv8 on the frame
    results = model(frame)

    detected_objects = []  # Store detected objects for speech

    # Process detections
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            label = model.names[int(box.cls[0])]  # Object name
            conf = float(box.conf[0])  # Confidence score

            # Determine object position (Left, Center, Right)
            frame_center = frame.shape[1] // 2
            object_center = (x1 + x2) // 2

            if object_center < frame_center - 100:
                position = "Left"
            elif object_center > frame_center + 100:
                position = "Right"
            else:
                position = "Center"

            detected_objects.append(f"{position} me {label}")

            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Speak detected objects
    if detected_objects:
        text_to_speak = ", ".join(detected_objects)
        engine.say(text_to_speak)
        engine.runAndWait()

    # Show frame
    cv2.imshow("Real-Time Detection with Speech", frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
