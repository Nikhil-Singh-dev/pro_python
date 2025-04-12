import torch
import cv2
import numpy as np


# YOLOv5 ka pre-trained model load karo
model = torch.hub.load('ultralytics/yolov5', 'yolov5s')


cap = cv2.VideoCapture(0)  # 0 means default webcam

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to RGB
    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # YOLO model se object detection run karo
    results = model(img)

    # Result ko numpy array me convert karo
    detections = results.pandas().xyxy[0]

    # Detected objects ko frame pe draw karo
    for _, row in detections.iterrows():
        x1, y1, x2, y2, conf, cls = int(row['xmin']), int(row['ymin']), int(row['xmax']), int(row['ymax']), row['confidence'], row['name']
        
        # Bounding box draw karo
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f'{cls} {conf:.2f}', (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Show output
    cv2.imshow('YOLOv5 Object Detection', frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

