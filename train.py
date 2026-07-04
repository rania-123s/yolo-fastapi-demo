import argparse
from ultralytics import YOLO


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fine-tune Ultralytics YOLO on a custom dataset"
    )
    parser.add_argument(
        "--data",
        default="dataset.yaml",
        help="Chemin du fichier YAML de description du dataset",
    )
    parser.add_argument(
        "--weights",
        default="yolo11n.pt",
        help="Fichier de poids de base pour le fine-tuning",
    )
    parser.add_argument(
        "--epochs",
        type=int,
        default=50,
        help="Nombre d'epochs d'entraînement",
    )
    parser.add_argument(
        "--imgsz",
        type=int,
        default=640,
        help="Taille des images utilisées pour l'entraînement",
    )
    parser.add_argument(
        "--batch",
        type=int,
        default=16,
        help="Taille de batch pendant l'entraînement",
    )
    parser.add_argument(
        "--name",
        default="custom_yolo",
        help="Nom du run de training (dossier runs/train/<name>)",
    )
    parser.add_argument(
        "--device",
        default="0",
        help="Device pour l'entraînement, par exemple '0' ou 'cpu'",
    )
    parser.add_argument(
        "--augment",
        action="store_true",
        help="Activer les augmentations d'image lors de l'entraînement",
    )
    parser.add_argument(
        "--cache",
        action="store_true",
        help="Activer le caching des images en mémoire pour accélérer l'I/O",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=0,
        help="Nombre de workers pour le chargement des données (0 = main process)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print("Démarrage du fine-tuning YOLO")
    print(f"  données : {args.data}")
    print(f"  poids initiaux : {args.weights}")
    print(f"  epochs : {args.epochs}")
    print(f"  image size : {args.imgsz}")
    print(f"  batch : {args.batch}")
    print(f"  nom du run : {args.name}")
    print(f"  device : {args.device}")
    print(f"  augment : {args.augment}")
    print(f"  cache   : {args.cache}")
    print(f"  workers : {args.workers}")

    model = YOLO(args.weights)
    model.train(
        data=args.data,
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        augment=args.augment,
        cache=args.cache,
        workers=args.workers,
        name=args.name,
        device=args.device,
    )

    print("Entraînement terminé.")
    print(
        f"Les poids finaux sont disponibles dans runs/train/{args.name}/weights/best.pt"
    )


if __name__ == "__main__":
    main()
