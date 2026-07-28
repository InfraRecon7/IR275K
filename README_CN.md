# IR275K

IR275K 是一个面向红外多帧超分辨率（infrared multi-frame super-resolution, IR-MFSR）的基准数据集。该数据集包含 594 个经过筛选的红外视频序列，共 275,196 帧，并提供固定的序列级训练/验证/测试划分，用于可复现的 x4 超分辨率评测。

IR275K 面向红外遥感场景构建。在这类场景中，重建质量、时序融合能力、鲁棒性和计算效率需要被同时评估。不同于随机帧级划分，IR275K 采用序列级划分，并保留红外成像中特有的受控差异，包括热对比度、时序噪声和帧间位移。

## 发布状态

本仓库正在准备公开发布。

- [x] 固定序列级划分文件已提供于 `meta/`。
- [x] 序列级元数据已提供于 `meta/sequence_metadata.csv`。
- [x] 评测脚本已提供于 `scripts/`。
- [x] 代码和元数据许可证文件已提供于 `LICENSE` 和 `DATA_LICENSE.md`。
- [x] 临时数据集下载链接已提供。
- [ ] 正式发布后将补充带有持久标识符的数据仓库记录。
- [ ] 参考配置文件和预训练 CGMamba 权重将在最终确认后发布。

## 数据集概览

| 项目 | 说明 |
| --- | --- |
| 数据集名称 | IR275K |
| 任务 | 红外多帧超分辨率 |
| 放大倍数 | x4 |
| 序列数量 | 594 |
| 帧数量 | 275,196 |
| 空间分辨率 | 640 x 512 像素 |
| MFSR 输入 | 连续三帧低分辨率红外图像 |
| 目标 | 高分辨率中心帧 |
| LR 生成方式 | 双三次下采样 |
| 评测指标 | 单通道图像上的 PSNR 和 SSIM |
| 边界裁剪 | 10 像素 |

## 下载

完整 IR275K 图像数据目前通过百度网盘临时提供。正式发布后，我们将补充带有持久标识符的数据仓库记录。

- 文件：`DATASET_IR275K.tar`
- 百度网盘：https://pan.baidu.com/s/1rlV_j1dUqRxSNyYB9JCd9A
- 提取码：`4rh9`

## 数据划分统计

IR275K 采用序列级划分。来自同一原始序列的帧不会同时出现在不同划分中。

| 划分 | 序列数 | 帧数 | 最短序列长度 | 最长序列长度 | 平均序列长度 | 中位序列长度 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 训练集 | 261 | 192,776 | 445 | 5,625 | 738.6 | 548 |
| 验证集 | 111 | 27,576 | 17 | 445 | 248.4 | 300 |
| 测试集 | 222 | 54,844 | 16 | 432 | 247.0 | 300 |
| 总计 | 594 | 275,196 | 16 | 5,625 | 463.3 | 400 |

## IR275K 关注的问题

IR275K 旨在暴露红外视频中常见、但容易被随机数据划分掩盖的失效模式。

- 弱热对比：红外信号强度取决于目标与背景之间的温度差异。
- 时序噪声：测试序列包含更重的高噪声尾部分布，用于形成受控的噪声域差异。
- 帧间位移：验证集和测试集覆盖比训练集更宽的运动范围，用于测试更困难对应关系下的鲁棒性。
- 弱纹理：均质的陆地和海洋场景要求模型在不幻觉生成结构的情况下实现无伪影重建。
- 结构化热边界：城市和低空城市场景用于测试方法是否能够保持边缘和局部强度过渡。

## 目录结构

公开发布的数据集采用如下结构。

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

`meta/` 目录包含固定的序列级划分文件和序列级元数据：

- `train_sequences.txt`
- `val_sequences.txt`
- `test_sequences.txt`
- `sequence_metadata.csv`

如有需要，可以通过如下命令从数据集目录重新生成元数据文件：

```bash
python scripts/build_meta.py --data-root /path/to/IR275K --out-dir meta
```

工具脚本需要 Python 3、NumPy 和 Pillow。

## 评测协议

所有方法应在相同协议下进行评测。

1. 使用 x4 超分辨率设置。
2. 通过双三次下采样从高分辨率红外帧生成低分辨率输入。
3. 多帧方法使用连续三帧低分辨率图像作为输入。
4. 单帧方法使用一帧低分辨率图像作为输入。
5. 重建高分辨率中心帧。
6. 在单通道重建结果上计算 PSNR 和 SSIM。
7. 计算指标前从图像边界裁剪 10 像素。
8. 报告 batch size 为 1 时的运行时间，并同时报告参数量和 FLOPs。

示例：

```bash
python scripts/evaluate.py \
  --pred /path/to/results/test \
  --gt /path/to/IR275K/test/HR \
  --crop 10 \
  --save metrics.json
```

## 数据来源

IR275K 从公开红外数据源整理构建。使用者也应遵守原始数据提供方的使用条款。

- AnyTSR++: Prompt-Oriented Any-Scale Thermal Super-Resolution for Unmanned Aerial Vehicle.
- Infrared video satellite aerial moving target detection dataset, Science Data Bank, CSTR: 31253.11.sciencedb.j00240.00077.
- A dataset of semi-synthetic detection for small infrared moving targets under complex backgrounds, Science Data Bank, CSTR: 31253.11.sciencedb.j00001.00231.

## 引用

如果你使用 IR275K，请引用数据集论文。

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

期刊版本正式发表后，请更新引用信息。

## 原始数据源引用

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

```text
Li Ruojing, Zeng Yaoyuan, Sheng Weidong, et al. Infrared video satellite aerial moving target detection dataset[DS/OL]. V2. Science Data Bank, 2025. https://cstr.cn/31253.11.sciencedb.j00240.00077. CSTR:31253.11.sciencedb.j00240.00077.
```

```text
Xiaoliang Sun, Liangchao Guo, Wenlong Zhang, et al. A dataset of semi-synthetic detection for small infrared moving targets under complex backgrounds[DS/OL]. V3. Science Data Bank, 2024. https://cstr.cn/31253.11.sciencedb.j00001.00231. CSTR:31253.11.sciencedb.j00001.00231.
```

## 许可证

本仓库中的代码、元数据、固定划分文件和评测脚本采用 MIT License 发布。

IR275K 中的图像数据整理自公开第三方红外数据集，仍需遵守原始数据提供方的许可证、使用条款和引用要求。详见 `DATA_LICENSE.md`。

## 联系方式

如有关于 IR275K 的问题，请联系：

- Jie Deng: dengjie241@mails.ucas.ac.cn

## 发布检查清单

- 添加发布压缩包的校验和。
- 添加带有持久标识符的正式数据仓库记录。
- 添加参考模型配置文件。
- 期刊版本正式发表后更新 BibTeX 引用。
