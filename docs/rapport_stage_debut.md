# Debut de rapport de stage

## Sujet

Developpement d'une API de detection d'objets basee sur Ultralytics YOLO et FastAPI.

## Problematique

Dans plusieurs domaines, l'analyse manuelle des images peut etre lente et repetitive.
Le besoin consiste a automatiser la detection d'objets dans des images afin de produire des resultats rapides, lisibles et exploitables par une autre application.

## Objectifs du projet

- Etudier le principe de la vision par ordinateur et de la detection d'objets.
- Integrer un modele YOLO pre-entraine avec Python.
- Etudier le fine-tuning / custom training d'un modele YOLO.
- Creer un dataset personnalise et annoter les images.
- Developper une API REST avec FastAPI.
- Permettre l'envoi d'une image via un endpoint `/predict`.
- Retourner les objets detectes sous forme JSON.
- Ajouter une interface web simple pour la demonstration.
- Utiliser Swagger pour tester et documenter l'API.

## Technologies utilisees

| Technologie | Role |
| --- | --- |
| Python | Langage principal |
| FastAPI | Developpement de l'API REST |
| Uvicorn | Serveur ASGI pour executer FastAPI |
| Ultralytics YOLO | Detection d'objets |
| Pillow | Lecture et conversion des images |
| HTML, CSS, JavaScript | Interface web de demonstration |
| Swagger | Documentation automatique de l'API |

## Plan propose

### Chapitre 1 : Presentation de l'entreprise

Presenter l'entreprise, son activite, son organisation et le service d'accueil.

### Chapitre 2 : Analyse du besoin

Presenter le contexte, la problematique, les objectifs fonctionnels et les objectifs techniques.

### Chapitre 3 : Etude theorique

Expliquer l'intelligence artificielle, le machine learning, le deep learning, la vision par ordinateur, puis le fonctionnement general de YOLO.

### Chapitre 4 : Conception

Presenter l'architecture de l'application, les cas d'utilisation et le diagramme de sequence.

### Chapitre 5 : Realisation

Decrire l'installation, la creation du projet, le developpement de l'API, l'integration de YOLO, l'interface web et le processus de custom training.

### Chapitre 6 : Fine-tuning et dataset personnalise

Expliquer la création d'un dataset annotations, la structure des fichiers, le fichier YAML de configuration, et l'entraînement d'un modèle personnalisé.

### Chapitre 7 : Tests et resultats

Presenter les tests effectues avec Swagger et l'interface web, puis ajouter des captures d'ecran des detections.

### Chapitre 7 : Conclusion et perspectives

Conclure sur le travail realise et proposer des ameliorations : webcam, detection video, dashboard, Docker ou deploiement cloud.

## Cas d'utilisation

Acteur principal : utilisateur.

Cas :

- Envoyer une image.
- Lancer la detection.
- Consulter les objets detectes.
- Consulter l'image annotee.

## Diagramme de sequence simplifie

```text
Utilisateur -> Interface Web : selectionner une image
Interface Web -> FastAPI : POST /predict
FastAPI -> YOLO : inference sur l'image
YOLO -> FastAPI : objets detectes
FastAPI -> Interface Web : JSON + image annotee
Interface Web -> Utilisateur : affichage des resultats
```

## Perspectives

- Detection en temps reel avec webcam.
- Traitement de videos.
- Sauvegarde des resultats dans une base de donnees.
- Tableau de bord pour visualiser les statistiques.
- Deploiement avec Docker.
