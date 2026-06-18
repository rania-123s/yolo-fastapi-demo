# Demo de stage - Detection d'objets avec YOLO et FastAPI

Ce projet montre comment exposer un modele Ultralytics YOLO dans une API REST FastAPI.
Il contient aussi une petite interface web pour envoyer une image et afficher les detections.

## Prerequis

- Python 3.12
- PowerShell ou CMD
- Connexion Internet au premier lancement pour telecharger le modele `yolo11n.pt`

## Installation

Depuis ce dossier :

```powershell
cd C:\Users\rania\Desktop\yolo-fastapi-demo
C:\Users\rania\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Lancement

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Ensuite ouvrir :

- Interface web : http://127.0.0.1:8000
- Documentation Swagger : http://127.0.0.1:8000/docs
- Test de sante : http://127.0.0.1:8000/health

## Endpoint principal

`POST /predict`

Parametres :

- `file` : image a analyser
- `confidence` : seuil de confiance, par defaut `0.25`
- `image_size` : taille d'inference YOLO, par defaut `640`

Exemple de resultat :

```json
{
  "filename": "voiture.jpg",
  "model": "yolo11n.pt",
  "image_size": {
    "width": 1280,
    "height": 720
  },
  "count": 2,
  "detections": [
    {
      "class_id": 2,
      "class_name": "car",
      "confidence": 0.9542,
      "bbox_xyxy": [120.2, 85.6, 710.4, 530.1]
    }
  ],
  "annotated_image": "data:image/jpeg;base64,..."
}
```

## Fine-tuning YOLO et dataset personnalisé

Ce projet peut être étendu pour entraîner un modèle YOLO sur des classes spécifiques à l'entreprise, au lieu de se limiter aux classes COCO pré-entraînées.

Structure recommandée du dataset :

```text
dataset/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

Exemple de fichier `dataset.yaml` :

```yaml
path: dataset
train: images/train
val: images/val
names:
  0: bouteille_selmi
```

À partir de ce dataset, lance l'entraînement :

```powershell
.\.venv\Scripts\python.exe train.py --data dataset.yaml --weights yolo11n.pt --epochs 50 --imgsz 640
```

Le modèle entraîné est sauvegardé dans `runs/train/custom_yolo/weights/best.pt`.

Pour utiliser ce nouveau modèle dans l'API FastAPI :

```powershell
$env:YOLO_MODEL = "runs/train/custom_yolo/weights/best.pt"
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

## Idee pour la demonstration

1. Lancer le serveur.
2. Ouvrir Swagger pour montrer la documentation automatique.
3. Ouvrir l'interface web.
4. Envoyer une image contenant des objets connus, par exemple voiture, personne, telephone.
5. Montrer le JSON et l'image annotee.
6. Faire une capture d'ecran pour le rapport.

## Architecture

```text
Utilisateur
  |
  v
Interface Web
  |
  v
FastAPI /predict
  |
  v
Modele YOLO Ultralytics
  |
  v
Detections JSON + image annotee
```
