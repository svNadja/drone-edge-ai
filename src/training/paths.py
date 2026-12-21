"""Zentrale Pfade des Projekts - von allen Notebooks per `from paths import ...` genutzt.

Datenfluss (ein Ordner pro Stufe):

    archives/raw_photos.zip     -> raw/fotos/            Originalfotos
    raw/fotos                   -> augmented/            generate_data.ipynb (Rauschen, Drehung, ...)
    (Label Studio: labeln, YOLO-Export)
    archives/labeled_export.zip -> labeled/              images/ + labels/ + classes.txt
    labeled/                    -> yolo_dataset/         prepare_data.ipynb (80/20 Split + data.yaml)
    yolo_dataset/data.yaml      -> models/yolo/runs/     train_model.ipynb
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # Ordner mit README.md

# --- Daten -------------------------------------------------------------
DATA = ROOT / "data"

ARCHIVES = DATA / "archives"                 # nur ZIPs (Quelle der Wahrheit, nicht verändern)
RAW_ZIP = ARCHIVES / "raw_photos.zip"        # Originalfotos
LABELED_ZIP = ARCHIVES / "labeled_export.zip"  # YOLO-Export aus Label Studio

# Originalfotos + erzeugte (augmentierte) Bilder
RAW = DATA / "raw"
RAW_IMAGES = RAW / "fotos"                   # Inhalt von raw_photos.zip
AUGMENTED = DATA / "augmented"               # Ausgabe von generate_data.ipynb (noch ohne Labels)

# Gelabelte Daten (Label Studio Export, YOLO-Format)
LABELED = DATA / "labeled"
LABELED_IMAGES = LABELED / "images"
LABELED_LABELS = LABELED / "labels"
CLASSES_TXT = LABELED / "classes.txt"

# Trainingsdatensatz (Split + data.yaml)
YOLO_DATASET = DATA / "yolo_dataset"
DATA_YAML = YOLO_DATASET / "data.yaml"

# --- Modelle -----------------------------------------------------------
MODELS_YOLO = ROOT / "models" / "yolo"       # Gewichte (yolo11s.pt) und Trainingsskript
YOLO_RUNS = MODELS_YOLO / "runs"             # Trainingsläufe (runs/detect/train...)
