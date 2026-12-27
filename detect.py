from ultralytics import YOLO
import cv2
import os

# Load YOLO model
model = YOLO("yolo11n.pt")

# Image folder
image_folder = "images"

# Process all images
for filename in os.listdir(image_folder):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(image_folder, filename)

        image = cv2.imread(image_path)

        if image is None:
            print(f"Could not read: {filename}")
            continue

        results = model(image)

        print(f"\nResults for {filename}:")

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                print(
                    f"{model.names[class_id]} "
                    f"- Confidence: {confidence:.2f}"
                )

            output = result.plot()

            cv2.imshow(f"Detection - {filename}", output)
            cv2.waitKey(0)
            cv2.destroyAllWindows()