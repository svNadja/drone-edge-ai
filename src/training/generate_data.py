from os import listdir
from pathlib import Path

ROOT = Path.cwd().resolve().parents[1]
DATA = ROOT / "data"
DATASETS = DATA / "datasets"
IMAGES_FOLDER= DATASETS / "images"

input_path= IMAGES_FOLDER
print(input_path)
output_path = input_path

input_images = listdir(input_path)
input_images.sort()
print(len(input_images))