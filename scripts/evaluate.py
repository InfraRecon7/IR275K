#!/usr/bin/env python3
"""Evaluate IR275K predictions with PSNR and SSIM."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image


def read_gray(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        return np.asarray(image.convert("L"), dtype=np.float64)


def crop_border(image: np.ndarray, crop: int) -> np.ndarray:
    if crop <= 0:
        return image
    if image.shape[0] <= 2 * crop or image.shape[1] <= 2 * crop:
        raise ValueError(f"Crop {crop} is too large for image shape {image.shape}")
    return image[crop:-crop, crop:-crop]


def psnr(pred: np.ndarray, gt: np.ndarray, max_value: float = 255.0) -> float:
    mse = np.mean((pred - gt) ** 2)
    if mse == 0:
        return float("inf")
    return 20.0 * math.log10(max_value / math.sqrt(mse))


def gaussian_kernel(size: int = 11, sigma: float = 1.5) -> np.ndarray:
    radius = size // 2
    axis = np.arange(-radius, radius + 1, dtype=np.float64)
    kernel = np.exp(-(axis**2) / (2 * sigma**2))
    kernel /= kernel.sum()
    return kernel


def gaussian_filter_reflect(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    pad = kernel.shape[0] // 2
    padded_x = np.pad(image, ((0, 0), (pad, pad)), mode="reflect")
    tmp = np.apply_along_axis(lambda row: np.convolve(row, kernel, mode="valid"), 1, padded_x)
    padded_y = np.pad(tmp, ((pad, pad), (0, 0)), mode="reflect")
    return np.apply_along_axis(lambda col: np.convolve(col, kernel, mode="valid"), 0, padded_y)


def ssim(pred: np.ndarray, gt: np.ndarray, max_value: float = 255.0) -> float:
    c1 = (0.01 * max_value) ** 2
    c2 = (0.03 * max_value) ** 2

    pred = pred.astype(np.float64)
    gt = gt.astype(np.float64)

    window = gaussian_kernel(11, 1.5)

    mu_pred = gaussian_filter_reflect(pred, window)[5:-5, 5:-5]
    mu_gt = gaussian_filter_reflect(gt, window)[5:-5, 5:-5]

    mu_pred_sq = mu_pred**2
    mu_gt_sq = mu_gt**2
    mu_pred_gt = mu_pred * mu_gt

    sigma_pred_sq = gaussian_filter_reflect(pred**2, window)[5:-5, 5:-5] - mu_pred_sq
    sigma_gt_sq = gaussian_filter_reflect(gt**2, window)[5:-5, 5:-5] - mu_gt_sq
    sigma_pred_gt = gaussian_filter_reflect(pred * gt, window)[5:-5, 5:-5] - mu_pred_gt

    ssim_map = ((2 * mu_pred_gt + c1) * (2 * sigma_pred_gt + c2)) / (
        (mu_pred_sq + mu_gt_sq + c1) * (sigma_pred_sq + sigma_gt_sq + c2)
    )
    return float(ssim_map.mean())


def iter_gt_images(gt_root: Path) -> list[Path]:
    return sorted(path for path in gt_root.glob("*/*.png") if path.is_file())


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate IR275K predictions.")
    parser.add_argument("--pred", type=Path, required=True, help="Prediction root, e.g. results/test.")
    parser.add_argument("--gt", type=Path, required=True, help="Ground-truth root, e.g. IR275K/test/HR.")
    parser.add_argument("--crop", type=int, default=10, help="Boundary crop before metric computation.")
    parser.add_argument("--save", type=Path, default=None, help="Optional JSON output path.")
    args = parser.parse_args()

    pred_root = args.pred.expanduser().resolve()
    gt_root = args.gt.expanduser().resolve()

    records = []
    for gt_path in iter_gt_images(gt_root):
        rel_path = gt_path.relative_to(gt_root)
        pred_path = pred_root / rel_path
        if not pred_path.is_file():
            raise FileNotFoundError(f"Missing prediction for {rel_path}: {pred_path}")

        pred = crop_border(read_gray(pred_path), args.crop)
        gt = crop_border(read_gray(gt_path), args.crop)
        if pred.shape != gt.shape:
            raise ValueError(f"Shape mismatch for {rel_path}: pred={pred.shape}, gt={gt.shape}")

        records.append(
            {
                "image": str(rel_path),
                "psnr": psnr(pred, gt),
                "ssim": ssim(pred, gt),
            }
        )

    if not records:
        raise RuntimeError(f"No PNG images found under {gt_root}")

    mean_psnr = float(np.mean([item["psnr"] for item in records]))
    mean_ssim = float(np.mean([item["ssim"] for item in records]))
    summary = {"num_images": len(records), "psnr": mean_psnr, "ssim": mean_ssim}

    print(f"Images: {summary['num_images']}")
    print(f"PSNR: {summary['psnr']:.4f}")
    print(f"SSIM: {summary['ssim']:.6f}")

    if args.save is not None:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        with args.save.open("w", encoding="utf-8") as f:
            json.dump({"summary": summary, "records": records}, f, indent=2)


if __name__ == "__main__":
    main()
