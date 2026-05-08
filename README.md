# Car Detection Using YOLOv8 from Aerial/Drone Images

## Project Overview
This project detects cars from aerial/drone-view images using the YOLOv8 object detection model.

The workflow includes:
- Collecting aerial/drone videos
- Extracting image frames
- Cleaning the dataset
- Annotating car objects
- Training YOLOv8 model
- Predicting cars in unseen images

---

## Technologies Used
- Python
- YOLOv8
- OpenCV
- VS Code
- Git
- GitHub

---

## Project Structure

```text
CAR_DETECTION_PROJECT
│
├── sample_outputs/
│   ├── frame_60.jpg
│   ├── frame_88.jpg
│   └── frame_100.jpg
│
├── annotate_cars.py
├── clean_data_script.py
├── extract_frames.py
├── show_boxes.py
├── data.yaml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How to Run

### 1. Clone repository
```bash
git clone https://github.com/poojashreer26/car_detection_Yolov8.git
```

### 2. Go to project folder
```bash
cd car_detection_Yolov8
```

### 3. Create virtual environment
```bash
python -m venv car_env
```

### 4. Activate environment
Windows:
```bash
car_env\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Run scripts
Extract frames:
```bash
python extract_frames.py
```

Clean data:
```bash
python clean_data_script.py
```

Annotate cars:
```bash
python annotate_cars.py
```

Show predictions:
```bash
python show_boxes.py
```

---

## Sample Outputs
Detection results are available in the `sample_outputs` folder.

---

## Future Improvements
- Improve detection accuracy
- Add real-time video detection
- Detect multiple object classes (car, bike, person, truck)

---

## Author
Poojashree