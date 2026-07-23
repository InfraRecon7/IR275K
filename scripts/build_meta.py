#!/usr/bin/env python3
"""Build IR275K split files and sequence metadata from a released dataset tree."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


SPLITS = ("train", "val", "test")


def list_sequences(root: Path, split: str) -> list[Path]:
    lr_root = root / split / "LR"
    if not lr_root.is_dir():
        raise FileNotFoundError(f"Missing directory: {lr_root}")
    return sorted(path for path in lr_root.iterdir() if path.is_dir())


def count_pngs(path: Path) -> int:
    return sum(1 for item in path.iterdir() if item.is_file() and item.suffix.lower() == ".png")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate IR275K metadata files.")
    parser.add_argument("--data-root", type=Path, required=True, help="Path to IR275K root directory.")
    parser.add_argument("--out-dir", type=Path, default=Path("meta"), help="Output metadata directory.")
    args = parser.parse_args()

    data_root = args.data_root.expanduser().resolve()
    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, str | int]] = []
    for split in SPLITS:
        seq_dirs = list_sequences(data_root, split)
        with (out_dir / f"{split}_sequences.txt").open("w", encoding="utf-8") as f:
            for seq_dir in seq_dirs:
                seq_id = seq_dir.name
                f.write(f"{seq_id}\n")

                lr_dir = data_root / split / "LR" / seq_id
                hr_dir = data_root / split / "HR" / seq_id
                if not hr_dir.is_dir():
                    raise FileNotFoundError(f"Missing paired HR directory: {hr_dir}")

                lr_count = count_pngs(lr_dir)
                hr_count = count_pngs(hr_dir)
                if lr_count != hr_count:
                    raise ValueError(f"Frame-count mismatch for {split}/{seq_id}: LR={lr_count}, HR={hr_count}")

                rows.append(
                    {
                        "sequence_id": seq_id,
                        "split": split,
                        "num_frames": lr_count,
                        "lr_dir": f"{split}/LR/{seq_id}",
                        "hr_dir": f"{split}/HR/{seq_id}",
                        "lr_width": 160,
                        "lr_height": 128,
                        "hr_width": 640,
                        "hr_height": 512,
                        "scale": 4,
                    }
                )

    with (out_dir / "sequence_metadata.csv").open("w", newline="", encoding="utf-8") as f:
        fieldnames = [
            "sequence_id",
            "split",
            "num_frames",
            "lr_dir",
            "hr_dir",
            "lr_width",
            "lr_height",
            "hr_width",
            "hr_height",
            "scale",
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote metadata for {len(rows)} sequences to {out_dir}")


if __name__ == "__main__":
    main()
