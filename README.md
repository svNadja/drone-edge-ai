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
│   ├── data.zip            # gelabelte Daten aus Label Studio
│   └── datasets/           # entpackte + vorbereitete Daten
├── mydata/                 # Label Studio Daten (Docker Volume)
├── models/yolo/            # YOLO Modelle (z.B. yolo11s.pt) und runs
├── src/training/
│   ├── Ablauf.ipynb        # Übersicht über den Ablauf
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
5. ZIP als `data/data.zip` speichern.

## 4. Dataset

**a) Mehr Daten erzeugen** -> `generate_data.ipynb`
- Bilder werden verändert (Rauschen, Helligkeit, Drehung), damit das Dataset größer wird.

**b) Daten vorbereiten** -> `prepare_data.ipynb`
- `data.zip` entpacken
- zufällig 80 % Training / 20 % Test aufteilen
- `data.yaml` erstellen (Pfade + Klassennamen)

## 5. Train Model

-> `train_model.ipynb`
- Start-Modell laden: `yolo11s.pt`
- Training mit `data.yaml` ( Bildgröße 640)
- Ergebnisse (Gewichte, Metriken) liegen in `models/yolo/runs/detect/train`
- Danach Validierung mit `model.val(...)`
