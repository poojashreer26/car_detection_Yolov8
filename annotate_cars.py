import cv2
import os

# 🔥 FULL PATH (IMPORTANT — don't change unless your path is different)
image_dir = r"C:\Users\Ashok\Desktop\car_detection_project\clean_data"
label_dir = r"C:\Users\Ashok\Desktop\car_detection_project\labels"

# Create labels folder if not exists
os.makedirs(label_dir, exist_ok=True)

# Get all images
images = [f for f in os.listdir(image_dir) if f.lower().endswith((".jpg", ".png"))]

print("Images found:", images)

# If no images → stop
if len(images) == 0:
    print("❌ No images found. Check path.")
    exit()

current_img = 0
drawing = False
ix, iy = -1, -1
boxes = []

# Mouse function
def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, boxes, img_copy

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            img_copy = param.copy()
            cv2.rectangle(img_copy, (ix, iy), (x, y), (0, 255, 0), 2)
            cv2.imshow("Image", img_copy)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        boxes.append((ix, iy, x, y))
        cv2.rectangle(param, (ix, iy), (x, y), (0, 255, 0), 2)


while current_img < len(images):

    img_path = os.path.join(image_dir, images[current_img])
    img = cv2.imread(img_path)

    if img is None:
        print("❌ Error loading:", img_path)
        current_img += 1
        continue

    clone = img.copy()
    img_copy = clone.copy()
    boxes = []

    cv2.namedWindow("Image")
    cv2.setMouseCallback("Image", draw_rectangle, clone)

    print(f"\n📌 Labeling: {images[current_img]}")
    print("👉 Draw box → Press 's' to save → Press 'n' to skip → Press 'q' to quit")

    while True:
        cv2.imshow("Image", clone)
        key = cv2.waitKey(1) & 0xFF

        # Save labels
        if key == ord("s"):
            h, w = img.shape[:2]
            label_path = os.path.join(label_dir, images[current_img].replace(".jpg", ".txt").replace(".png", ".txt"))

            with open(label_path, "w") as f:
                for (x1, y1, x2, y2) in boxes:
                    x_center = ((x1 + x2) / 2) / w
                    y_center = ((y1 + y2) / 2) / h
                    width = abs(x2 - x1) / w
                    height = abs(y2 - y1) / h

                    f.write(f"0 {x_center} {y_center} {width} {height}\n")

            print("✅ Saved:", label_path)
            break

        # Next image
        elif key == ord("n"):
            print("⏭ Skipped")
            break

        # Quit
        elif key == ord("q"):
            cv2.destroyAllWindows()
            exit()

    current_img += 1

cv2.destroyAllWindows()