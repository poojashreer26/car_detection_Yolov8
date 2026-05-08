import cv2
import os

image_dir = r"C:\Users\Ashok\Desktop\car_detection_project\clean_data"
label_dir = r"C:\Users\Ashok\Desktop\car_detection_project\labels"

images = [f for f in os.listdir(image_dir) if f.endswith(".jpg")]

for img_name in images:

    img_path = os.path.join(image_dir, img_name)
    label_path = os.path.join(label_dir, img_name.replace(".jpg", ".txt"))

    img = cv2.imread(img_path)

    if img is None:
        continue

    h, w = img.shape[:2]

    # If label file exists
    if os.path.exists(label_path):
        with open(label_path, "r") as f:
            lines = f.readlines()

            for line in lines:
                data = line.strip().split()
                cls, x, y, bw, bh = map(float, data)

                # Convert YOLO → pixel
                x1 = int((x - bw/2) * w)
                y1 = int((y - bh/2) * h)
                x2 = int((x + bw/2) * w)
                y2 = int((y + bh/2) * h)

                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(img, "car", (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    cv2.imshow("Check Labels", img)

    key = cv2.waitKey(0)

    if key == ord("q"):
        break

cv2.destroyAllWindows()