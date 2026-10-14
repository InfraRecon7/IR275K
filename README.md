# IR275K

IR275K is a benchmark for infrared multi-frame super-resolution (IR-MFSR). It contains 594 curated infrared video sequences with 275,196 frames and provides fixed sequence-level train/validation/test splits for reproducible x4 super-resolution evaluation.

The benchmark is designed for infrared remote sensing scenarios where reconstruction quality, temporal fusion, robustness, and computational efficiency must be evaluated together. Unlike random frame-level splits, IR275K uses sequence-level partitioning and preserves controlled differences in infrared-specific imaging conditions, including thermal contrast, temporal noise, and inter-frame displacement.

## Release Status

This repository is being prepared for public release.

- [x] Fixed sequence-level split files are available in `meta/`.
- [x] Sequence metadata is available in `meta/sequence_metadata.csv`.
- [x] Evaluation scripts are available in `scripts/`.
- [x] Code and metadata license files are available in `LICENSE` and `DATA_LICENSE.md`.
- [x] Temporary dataset download link is available.
- [ ] A formal repository record with a persistent identifier will be added after final release.
- [ ] Reference configurations and pretrained CGMamba weights will be released after final verification.

## Dataset Overview

| Item                | Description                                      |
| ------------------- | ------------------------------------------------ |
| Dataset name        | IR275K                                           |
| Task                | Infrared multi-frame super-resolution            |
| Scale factor        | x4                                               |
| Number of sequences | 594                                              |
| Number of frames    | 275,196                                          |
| Spatial resolution  | 640 x 512 pixels                                 |
| Input for MFSR      | Three consecutive low-resolution infrared frames |
| Target              | High-resolution center frame                     |
| LR generation       | Bicubic downsampling                             |
| Evaluation metrics  | PSNR and SSIM on single-channel images           |
| Boundary crop       | 10 pixels                                        |

## Download

The full IR275K image data is currently available through a temporary Baidu Netdisk link. A formal repository record with a persistent identifier will be added after final release.

- File: `DATASET_IR275K.tar`
- Baidu Netdisk: https://pan.baidu.com/s/1rlV_j1dUqRxSNyYB9JCd9A
- Extraction code: `4rh9`

## Split Statistics

IR275K is split at the sequence level. No frame from the same original sequence appears in more than one partition.

| Split      | Sequences | Frames  | Min length | Max length | Mean length | Median length |
| ---------- | ---------:| -------:| ----------:| ----------:| -----------:| -------------:|
| Train      | 261       | 192,776 | 445        | 5,625      | 738.6       | 548           |
| Validation | 111       | 27,576  | 17         | 445        | 248.4       | 300           |
| Test       | 222       | 54,844  | 16         | 432        | 247.0       | 300           |
| Total      | 594       | 275,196 | 16         | 5,625      | 463.3       | 400           |

## What IR275K Tests

IR275K is intended to expose failure modes that are common in infrared video but can be hidden by random data partitioning.

- Weak thermal contrast: infrared signal strength depends on temperature differences between targets and backgrounds.
- Temporal noise: test sequences include a heavier upper tail of temporal noise, providing a controlled noise-domain gap.
- Inter-frame displacement: validation and test splits cover a wider motion range than the training split, testing robustness under harder correspondence conditions.
- Weak texture: homogeneous land and ocean scenes require artifact-free reconstruction without hallucinated structure.
- Structured thermal boundaries: urban and low-altitude scenes test whether methods preserve edges and local intensity transitions.

## Directory Layout

The released dataset follows the structure below.

```text
IR275K/
  train/
    HR/
    LR/
  val/
    HR/
    LR/
  test/
    HR/
    LR/
  meta/
    train_sequences.txt
    val_sequences.txt
    test_sequences.txt
    sequence_metadata.csv
  scripts/
    build_meta.py
    evaluate.py
  configs/
```

The `meta/` directory contains the fixed sequence-level split files and sequence-level metadata:

- `train_sequences.txt`
- `val_sequences.txt`
- `test_sequences.txt`
- `sequence_metadata.csv`

The metadata files can be regenerated from the dataset tree if needed:

```bash
python scripts/build_meta.py --data-root /path/to/IR275K --out-dir meta
```

The utility scripts require Python 3, NumPy, and Pillow.

## Evaluation Protocol

All methods should be evaluated under the same protocol.

1. Use x4 super-resolution.
2. Generate low-resolution inputs from high-resolution infrared frames by bicubic downsampling.
3. Use three consecutive LR frames for multi-frame methods.
4. Use one LR frame for single-image methods.
5. Reconstruct the high-resolution center frame.
6. Compute PSNR and SSIM on single-channel reconstructions.
7. Crop 10 pixels from the image boundary before metric computation.
8. Report runtime with batch size 1, together with parameter count and FLOPs.

Example:

```bash
python scripts/evaluate.py \
  --pred /path/to/results/test \
  --gt /path/to/IR275K/test/HR \
  --crop 10 \
  --save metrics.json
```

## Data Sources

IR275K is curated from public infrared data sources. Users should also follow the terms of the original data providers.

- AnyTSR++: Prompt-Oriented Any-Scale Thermal Super-Resolution for Unmanned Aerial Vehicle.
- SatVideoIRSDT: [dataset paper](https://doi.org/10.11834/jig.250536), Journal of Image and Graphics, 31(9):3321–3335, 2026; [dataset record](https://doi.org/10.57760/sciencedb.j00240.00077), V2, Science Data Bank, 2025.
- A dataset of semi-synthetic detection for small infrared moving targets under complex backgrounds, Science Data Bank, CSTR: 31253.11.sciencedb.j00001.00231.

## Citation

If you use IR275K, please cite the dataset paper.

```bibtex
@misc{deng2026ir275k,
  title={IR275K: A Benchmark for Infrared Multi-Frame Super-Resolution Toward Efficient Remote Sensing},
  author={Deng, Jie and Wang, Heyang and Wang, Changxin and Shen, Junkai and Chen, Hongyi and He, Zhiping and Qi, Hongxing and Zhang, Xudong and Wang, Jianyu},
  year={2026},
  eprint={2607.22380},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  url={https://arxiv.org/abs/2607.22380}
}
```

Please update the citation after the journal version is formally published.

## Source Dataset Citations

```bibtex
@article{li2025anytsrpp,
  title={AnyTSR++: Prompt-Oriented Any-Scale Thermal Super-Resolution for Unmanned Aerial Vehicle},
  author={Li, Mengyuan and Fu, Changhong and Lu, Ziyu and Zhang, Zijie and Zuo, Haobo and Yao, Liangliang},
  journal={IEEE Transactions on Geoscience and Remote Sensing},
  volume={63},
  pages={1--15},
  year={2025},
  doi={10.1109/TGRS.2025.3630597}
}
```

For the SatVideoIRSDT-derived portion of IR275K, please cite both the dataset paper and the data record:

```bibtex
@article{li2026satvideodataset,
  title={Infrared video satellite aerial moving target detection dataset and its evaluation},
  author={Li, Ruojing and Li, Zhaoxu and Chen, Nuo and Guo, Gaowei and Dou, Zechao and Long, Zhengxing and Luo, Yihang and Zeng, Yaoyuan and Sheng, Weidong and Li, Boyang and others},
  journal={Journal of Image and Graphics},
  volume={31},
  number={9},
  pages={3321--3335},
  year={2026},
  doi={10.11834/jig.250536}
}
```

```bibtex
@misc{li2025dataset,
  title={Infrared video satellite aerial moving target detection dataset},
  author={Li, Ruojing and Zeng, Yaoyuan and Sheng, Weidong and Li, Boyang and Li, Zhaoxu and Chen, Nuo and Guo, Gaowei and Dou, Zechao and Long, Zhengxing and Luo, Yihang and others},
  year={2025},
  publisher={Science Data Bank},
  version={2},
  doi={10.57760/sciencedb.j00240.00077},
  url={https://doi.org/10.57760/sciencedb.j00240.00077}
}
```

```text
Xiaoliang Sun, Liangchao Guo, Wenlong Zhang, et al. A dataset of semi-synthetic detection for small infrared moving targets under complex backgrounds[DS/OL]. V3. Science Data Bank, 2024. https://cstr.cn/31253.11.sciencedb.j00001.00231. CSTR:31253.11.sciencedb.j00001.00231.
```

## License

The code, metadata, fixed split files, and evaluation scripts in this repository are released under the MIT License.

The image data in IR275K is curated from public third-party infrared datasets and remains subject to the licenses, terms of use, and citation requirements of the original data providers. See `DATA_LICENSE.md` for details.

## Contact

For questions about IR275K, please contact:

- Jie Deng: dengjie241@mails.ucas.ac.cn

## Release Checklist

- Add checksums for released archives.
- Add a formal repository record with a persistent identifier.
- Add reference model configuration files.
- Update the BibTeX entry after journal publication.
