"""Rebuild the 7,311-image ChestX-ray14 subset used in this project.

1. Download ChestX-ray14 from the NIH (https://nihcc.app.box.com/v/ChestXray-NIHCC)
   and extract the `images_*.tar.gz` archives into one folder.
2. Run:  python tools/build_subset.py <folder with the NIH .png images>

Each image listed in data/data/nih/images_subset_300.txt is converted to grayscale and
resized to 300 x 300 (bilinear), exactly as in notebooks/process_NIH_dataset_to_subset.ipynb.
The result goes to data/data/nih_300/, the folder the training notebooks read from
(skip their "unzip" cell).
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LIST = ROOT / "data" / "data" / "nih" / "images_subset_300.txt"
OUT = ROOT / "data" / "data" / "nih_300"


def main(src: Path) -> None:
    names = LIST.read_text().split()
    OUT.mkdir(parents=True, exist_ok=True)
    missing = []
    for i, name in enumerate(names):
        path = src / name
        if not path.exists():
            missing.append(name)
            continue
        Image.open(path).convert("L").resize((300, 300), Image.BILINEAR).save(OUT / name)
        if i % 500 == 0:
            print(f"{i}/{len(names)}")
    print(f"Done: {len(names) - len(missing)}/{len(names)} images written to {OUT}")
    if missing:
        print(f"{len(missing)} images not found, e.g. {missing[:5]}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
