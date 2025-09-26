# train_rtdetr.py
from ultralytics import RTDETR

# Create a new RT-DETR model from a pre-trained checkpoint
model = RTDETR('rtdetr-l.pt')

# Define the path to your data.yaml file
data_yaml_path = './data.yaml'

# Train the model on your custom dataset
results = model.train(
    data=data_yaml_path,
    project='runs',
    epochs=20,      # You can adjust this
    imgsz=640,       # You can adjust this
    batch=16,        # You can adjust this
    name='rtdetr_logo_detection'
)