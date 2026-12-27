from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolo11n.pt")

# Open video
video = cv2.VideoCapture("sample_video2.mp4")

if not video.isOpened():
    print("Error: Could not open video!")
    exit()

while True:
    success, frame = video.read()

    if not success:
        break

    # Detect and track multiple objects
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.15,
        iou=0.5,
        imgsz=960,
        verbose=False
    )

    result = results[0]

    # Count detected objects
    if result.boxes is not None:
        print("Objects detected:", len(result.boxes))

    # Draw boxes and tracking IDs
    annotated_frame = result.plot()

    cv2.imshow(
        "Multiple Object Detection and Tracking",
        annotated_frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()