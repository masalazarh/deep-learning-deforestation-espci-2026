import os
import kagglehub

dataset_path = os.path.join(os.path.dirname(__file__), "../data")

# Download dataset froom Kaggle
#path = kagglehub.dataset_download("isaienkov/deforestation-in-ukraine", path=dataset_path)
print("Dataset in:", path)