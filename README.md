# Comparison of Anomaly Detection Methods in Chest X-rays

___

## Overview
This project, conducted as part of the INF8225 course at Polytechnique Montréal, compares several anomaly detection 
methods in the context of medical imaging. Inspired by the paper 
*Anomaly Detection in Medical Imaging with Deep Perceptual Autoencoders*, the project focuses on Deep Isolation Forest 
(Deep IF), Perceptual Image Anomaly Detection (PIAD), and Deep Perceptual Autoencoder (DPA) methods applied to chest 
X-ray datasets. The evaluation includes metrics such as ROC-AUC, accuracy, and F1 score, as well as the analysis of 
confusion matrices. The project compares its results with those reported in the original paper, 
crediting the code repository where implementations were utilized.

## Results

All three methods learn from normal chest X-rays only, then flag the abnormal ones. Experiments use a 7,311-image subset of ChestX-ray14 (resized to 300 × 300); the test set holds 1,344 images, about half of them abnormal:

| Method | ROC-AUC | Accuracy | F1 | ROC-AUC in the original paper |
|---|---|---|---|---|
| Deep Isolation Forest | 0.760 | 0.704 | 0.730 | 0.766 |
| PIAD (GAN) | 0.885 | 0.815 | 0.804 | 0.88 |
| **DPA (perceptual autoencoder)** | **0.925** | **0.865** | **0.864** | 0.920 |

The paper's results are **reproduced** on all three methods.

![ROC curves of the three methods](plots/comparaisonRoc.png)

Limitations we are aware of: the decision threshold behind accuracy and F1 was picked on the test set (it should have been picked on a validation split), and each model was trained once.

## Contents
The project is organized as follows:
1. **notebooks**: Contains all the notebooks used to launch the various training sessions and analyzes them from Google Colab.
2. **anomaly_detection**: Package containing the implementation of the various models used (see **Credits**).
3. **data**: The list of the 7,311 [ChestX-ray14](https://nihcc.app.box.com/v/ChestXray-NIHCC) images used (`data/data/nih/images_subset_300.txt`), the NIH labels file and the raw results. The images themselves are not stored in the repository (see **Data**).
4. **folds** and **configs**: Train/test splits and the configuration of every run.
5. **tools/build_subset.py**: Rebuilds the image subset from the NIH dataset.
6. **Comparison_of_Anomaly_Detection_Methods_in_Chest_X-rays.pdf**: Our “article” contains an in-depth analysis of our results and comparisons between the different models.

## Data
The images come from ChestX-ray14, published by the NIH Clinical Center. To rebuild the exact subset used here:
1. Download the dataset from the [NIH page](https://nihcc.app.box.com/v/ChestXray-NIHCC) and extract the `images_*.tar.gz` archives into one folder.
2. Run `pip install pillow`, then `python tools/build_subset.py <folder with the NIH images>`.

The script converts the 7,311 listed images to grayscale 300 × 300, as `notebooks/process_NIH_dataset_to_subset.ipynb` did, and writes them to `data/data/nih_300/`, where the training notebooks read them (skip their unzip cell).

## How to Use
This project is designed to be executed from notebooks, originally intended for Google Colab. To use:
1. Clone the repository to your local machine.
2. Rebuild the image subset (see **Data**).
3. Open and run the provided notebooks in your preferred environment, following the instructions they contain to reproduce the experiments.

## Contributors
- [Léo Valette](https://github.com/deca1111)
- [Daniel Alejandro Galindo Lazo](https://github.com/danigl00)
- [Isabel Sarzo Wabi](https://github.com/isabelsarzo)

## Credits
The model implementations in `anomaly_detection/` come from [ninatu/anomaly_detection](https://github.com/ninatu/anomaly_detection), released under the Apache License 2.0.

Papers behind the three methods:
- DPA: Shvetsova, Bakker, Fedulova, Schulz, Dylov, [*Anomaly Detection in Medical Imaging With Deep Perceptual Autoencoders*](https://arxiv.org/abs/2006.13265), IEEE Access, 2021.
- PIAD: Tuluptceva, Bakker, Fedulova, Konushin, [*Perceptual Image Anomaly Detection*](https://arxiv.org/abs/1909.05904), 2019.
- Deep IF: Ouardini et al., *Towards Practical Unsupervised Anomaly Detection on Retinal Images*, 2019.

Dataset: Wang et al., *ChestX-ray8: Hospital-scale Chest X-ray Database and Benchmarks on Weakly-Supervised Classification and Localization of Common Thorax Diseases*, CVPR 2017.

## License
The code taken from [ninatu/anomaly_detection](https://github.com/ninatu/anomaly_detection) is distributed under the [Apache License 2.0](LICENSE), as required by its authors. Our notebooks, figures and report belong to the three contributors listed above.
