# Logo Detection Model - 26/09/2025

This folder contains the trained logo detection model and associated training files created on 26th September 2025.

## 📋 Contents

- **`best.pt`** - Trained RT-DETR logo detection model (fine-tuned)
- **`train_rtdetr.py`** - Training script used for model fine-tuning
- **`data.yaml`** - Dataset configuration file
- **`requirements_rtdetr.txt`** - Python dependencies for training

## 🔧 Base Model

**Base Model:** RT-DETR-L (Real-Time Detection Transformer - Large)
- Pre-trained weights: `rtdetr-l.pt`
- Framework: Ultralytics YOLO (RT-DETR implementation)

## 📊 Dataset

**Dataset Location:** `../celebrity-face-detection-experiment/data/train/logos/`

**Dataset Structure:**
```
data/train/logos/
├── images/
│   ├── train/     # Training images
│   └── val/       # Validation images
└── labels/
    ├── train/     # Training annotations (YOLO format)
    └── val/       # Validation annotations (YOLO format)
```

**Classes:**
- Number of classes: 1
- Class names: ['Audi'] (Audi logo detection)

## 🚀 Training Your Own Model

If you want to train your own logo detection model, follow these steps:

### Prerequisites
1. **Clone both repositories as siblings:**
   ```bash
   git clone <celebrity-face-detection-experiment-repo>
   git clone <logo-detection-models-repo>
   ```

2. **Set up Python environment:**
   ```bash
   cd logo-detection-models/logo-detection-26-09-2025
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements_rtdetr.txt
   ```

3. **Prepare your dataset:**
   - Place your training data in: `../../celebrity-face-detection-experiment/data/train/logos/`
   - Ensure YOLO format annotations
   - Update `data.yaml` with your class names and paths

### Training Steps
1. **Navigate to this directory:**
   ```bash
   cd logo-detection-models/logo-detection-26-09-2025
   ```

2. **Activate virtual environment:**
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Run training:**
   ```bash
   python train_rtdetr.py
   ```

4. **After training completes:**
   - New model will be saved as `best.pt` in the current directory
   - Create a new dated folder (e.g., `logo-detection-ddmmyyyy`) for your model
   - Copy the trained model and update paths accordingly

### Training Script Features
- Fine-tuning of RT-DETR-L base model
- YOLO format dataset support
- Custom logo detection configuration
- Automatic model saving and evaluation

## 📈 Model Performance

This model is specifically fine-tuned for Audi logo detection with:
- Real-time inference capability
- High accuracy on logo detection tasks
- Optimized for video processing applications

## 🔗 Integration

This model is designed to be mounted into Docker containers using relative paths:
```
../logo-detection-models/logo-detection-26-09-2025/best.pt
```

## 📋 Requirements

See `requirements_rtdetr.txt` for Python dependencies needed to run the training script and inference.

## 🎯 Usage

The trained model (`best.pt`) can be used with the RT-DETR framework for:
- Real-time logo detection in images
- Video processing with logo detection
- Integration with web applications

## 📅 Training Information

- **Training Date:** 26th September 2025
- **Base Model:** RT-DETR-L
- **Dataset:** Custom Audi logo dataset
- **Training Framework:** Ultralytics RT-DETR