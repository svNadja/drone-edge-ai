# drone-edge-ai
Research project on real-time drone footage analysis using quantized YOLO models on edge devices (Raspberry Pi 5). Focuses on object detection, INT8 quantization, inference performance, and real-time video processing.

## 1. Setup venv

Im Projektordner im Terminal ausführen:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

In PyCharm / Jupyter den Interpreter `venv` auswählen.

## 2. Struktur

```
drone-edge-ai/
├── data/
│   ├── archives/           # nur ZIPs: raw_photos.zip, labeled_export.zip
│   ├── raw/fotos/          # Originalfotos (aus raw_photos.zip)
│   ├── augmented/          # erzeugte Bilder (generate_data.ipynb), noch ohne Labels
│   ├── labeled/            # Label-Studio-Export: images/, labels/, classes.txt
│   └── yolo_dataset/       # train/ + val/ + data.yaml (prepare_data.ipynb)
├── mydata/                 # Label Studio Daten (Docker Volume)
├── models/yolo/            # YOLO Modelle (z.B. yolo11s.pt) und runs
├── src/training/
│   ├── Ablauf.ipynb        # Übersicht über den Ablauf
│   ├── paths.py            # zentrale Pfade (von allen Notebooks importiert)
│   ├── generate_data.ipynb # mehr Daten erzeugen (Augmentation)
│   ├── prepare_data.ipynb  # 80/20 Split + data.yaml
│   └── train_model.ipynb   # YOLO Training
├── docker-compose.yml      # Label Studio
└── requirements.txt
```

## 3. LabelStudio

1. Label Studio lokal starten:
   ```bash
   docker compose up -d
   ```
2. Im Browser öffnen: http://localhost:8080
3. Bilder hochladen und labeln (Bounding Boxes).
4. Export im Format **YOLO** als ZIP herunterladen.
5. ZIP als `data/archives/labeled_export.zip` speichern.

## 4. Dataset

**a) Mehr Daten erzeugen** -> `generate_data.ipynb`
- Liest `data/raw/fotos/` (aus `raw_photos.zip`), schreibt nach `data/augmented/`.
- Bilder werden verändert (Rauschen, Helligkeit, Drehung), damit das Dataset größer wird.

**b) Daten vorbereiten** -> `prepare_data.ipynb`
- `labeled_export.zip` nach `data/labeled/` entpacken
- zufällig 80 % Training / 20 % Validierung nach `data/yolo_dataset/` aufteilen
- `data.yaml` erstellen (Pfade + Klassennamen)

## 5. Train Model

-> `train_model.ipynb`
- Start-Modell laden: `yolo11s.pt`
- Training mit `data.yaml` ( Bildgröße 640)
- Ergebnisse (Gewichte, Metriken) liegen in `models/yolo/runs/detect/train`
- Danach Validierung mit `model.val(...)`
