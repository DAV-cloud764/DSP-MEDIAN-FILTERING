# Digital Image Noise Reduction System Using Median Filtering

**Digital Signal Processing (DSP) Academic Project**

A Python-based digital image processing application that reduces salt-and-pepper noise using the Median Filtering algorithm. The system provides image comparison, configurable noise generation, filter-size selection and quantitative image-quality evaluation.

---

## 1. Project Overview

Digital images can be affected by unwanted noise during acquisition, transmission and storage. Salt-and-pepper noise is a common form of impulse noise that appears as random black and white pixels.

This project investigates the use of Median Filtering to reduce salt-and-pepper noise while preserving important image details.

The project implements image-processing algorithms using Python, NumPy and OpenCV, evaluates their performance experimentally, and provides a desktop application built with Tkinter.

## 2. Project Objectives

The main objectives are to:

1. Obtain sample digital images for experimental evaluation.
2. Introduce different levels of salt-and-pepper noise.
3. Implement the Median Filtering algorithm.
4. Compare different filter neighbourhood sizes.
5. Evaluate image restoration using Mean Squared Error (MSE) and Peak Signal-to-Noise Ratio (PSNR).
6. Develop a graphical desktop application for image restoration and comparison.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| NumPy | Numerical operations and manual median filtering |
| OpenCV | Image loading and optimized image processing |
| Pillow | Displaying images in Tkinter |
| Tkinter | Desktop graphical user interface |
| Matplotlib | Experimental graphs and visualizations |
| JupyterLab | Research and experimental environment |
| Git and GitHub | Version control and project hosting |

## 4. System Architecture

The project is organised into separate components:

### Image Processing Module

`src/image_processing.py`

Contains the main image-processing functions:

- Salt-and-pepper noise generation.
- OpenCV median filtering.
- Manual NumPy median filtering.
- MSE calculation.
- PSNR calculation.

### Graphical Interface

`src/app.py`

Provides the desktop application, including:

- Image uploading.
- Noise-density selection.
- Median-filter size selection.
- Noise generation.
- Image restoration.
- Original, noisy and restored image comparison.
- Image-quality measurements.
- Saving restored images.

### Experimental Environment

`DSP_Median_Filtering.ipynb`

Contains the experimental procedures, image-quality evaluations, performance graphs and multi-image validation.

## 5. Median Filtering Algorithm

Median Filtering is a nonlinear spatial filtering technique used to reduce impulse noise.

The algorithm operates on a neighbourhood of pixels around a target pixel.

For a selected kernel size, such as 3 × 3:

1. Extract the neighbourhood around the target pixel.
2. Arrange the pixel values in ascending order.
3. Calculate the median value.
4. Replace the target pixel with the calculated median.
5. Repeat the operation across the image.

Mathematically:

\[
I_{\text{filtered}}(x,y)
=
\operatorname{median}
\{I(i,j):(i,j)\in W_{x,y}\}
\]

Where:

- \(I\) represents the input image.
- \(W_{x,y}\) represents the local pixel neighbourhood.
- \(I_{\text{filtered}}\) represents the restored image.

The project supports three kernel sizes:

- 3 × 3
- 5 × 5
- 7 × 7

Two implementations are available:

**OpenCV implementation**

Uses `cv2.medianBlur()` for optimized processing.

**Manual NumPy implementation**

Uses NumPy neighbourhood extraction and median calculations to demonstrate the internal operation of the algorithm.

The manual implementation was verified against OpenCV for all three kernel sizes, producing identical pixel outputs in the tested flower-image experiment.

## 6. Experimental Methodology

The experimental evaluation investigates how noise density and filter size influence image restoration performance.

### Test image categories

Three image categories were used:

- Flowers
- Building
- Leaves

The experimental images are synthetic test images generated for this project.

### Experimental parameters

| Parameter | Configuration |
|---|---|
| Image categories | 3 |
| Noise densities | 5%, 10%, 20%, 30% |
| Filter sizes | 3 × 3, 5 × 5, 7 × 7 |
| Random seeds | 42, 43, 44, 45, 46 |
| Baseline | No filtering |

Each configuration was evaluated using five random seeds.

Total evaluations:

\[
3 \times 4 \times 5 \times 4 = 240
\]

These consist of:

- 180 filtering evaluations.
- 60 unfiltered baseline evaluations.

The aggregated results contain 48 records.

## 7. Performance Evaluation Metrics

Two quantitative metrics are used.

### Mean Squared Error (MSE)

MSE measures the average squared difference between the original and processed images.

\[
MSE =
\frac{1}{MN}
\sum_{i=1}^{M}
\sum_{j=1}^{N}
[I(i,j)-K(i,j)]^2
\]

A lower MSE generally indicates a smaller reconstruction error.

### Peak Signal-to-Noise Ratio (PSNR)

PSNR measures the reconstruction quality in decibels.

\[
PSNR =
10\log_{10}
\left(\frac{MAX^2}{MSE}\right)
\]

For 8-bit images:

\[
MAX = 255
\]

A higher PSNR generally indicates better reconstruction quality.

Both metrics require a clean reference image. In our controlled experiments, the original image is available before synthetic noise is introduced.

## 8. Experimental Findings

The experiments identified the following best-performing filter sizes for the tested image categories.

| Image category | 5% noise | 10% noise | 20% noise | 30% noise |
|---|---|---|---|---|
| Flowers | 3 × 3 | 3 × 3 | 5 × 5 | 5 × 5 |
| Building | 3 × 3 | 3 × 3 | 3 × 3 | 5 × 5 |
| Leaves | 3 × 3 | 3 × 3 | 5 × 5 | 5 × 5 |

These results show that filter performance depends on both noise density and image characteristics.

The results represent our tested sample images and experimental settings; they should not be interpreted as universal filter-selection rules.

## 9. Project Structure

```text
DSP-MEDIAN-FILTERING/
│
├── dataset/
│   ├── original/
│   └── processed/
│
├── experiments/
│
├── results/
│   ├── images/
│   ├── graphs/
│   ├── validation_results.csv
│   ├── multi_image_validation.csv
│   └── multi_image_summary.csv
│
├── src/
│   ├── __init__.py
│   ├── app.py
│   └── image_processing.py
│
├── DSP_Median_Filtering.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## 10. Installation and Setup

### Prerequisites

- Python 3.11 or a compatible Python version.
- Git.
- Windows, Linux or macOS with a supported Tkinter installation.

### Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

Enter the project directory:

```bash
cd DSP-MEDIAN-FILTERING
```

### Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 11. Running the Application

From the project root, execute:

```powershell
python -m src.app
```

The desktop application will open.

### How to use the application

1. Select an image using **Upload Image**.
2. Select the desired noise density.
3. Select a median-filter kernel size.
4. Click **Generate Noise**.
5. Click **Apply Median Filter**.
6. Compare the original, noisy and restored images.
7. Review MSE and PSNR measurements.
8. Click **Save Restored Image** to save the result.

## 12. Running the Experiments

To explore the experimental implementation:

```powershell
jupyter lab
```

Open:

`DSP_Median_Filtering.ipynb`

The notebook contains the image-processing experiments, evaluation metrics, comparative visualizations and multi-image validation.

## 13. Current Project Status

### Implemented

- Salt-and-pepper noise generation.
- Configurable noise densities.
- OpenCV median filtering.
- Manual NumPy median-filter implementation.
- 3 × 3, 5 × 5 and 7 × 7 kernel comparisons.
- MSE and PSNR calculations.
- Multi-image experimental evaluation.
- Verification against OpenCV.
- Tkinter desktop application.
- Original, noisy and restored image comparison.
- Saving restored images.

### Planned improvements

- Experimental filter recommendation feature.
- Interactive performance dashboard.
- Additional experimental image datasets.
- Further GUI refinement and testing.

## 14. Limitations

- The experimental dataset currently covers three synthetic image categories.
- Experimental filter recommendations are limited to the tested images and noise conditions.
- MSE and PSNR require an available clean reference image.
- The current application uses synthetic salt-and-pepper noise for controlled evaluation.

## 15. Future Work

Potential improvements include:

- Supporting additional image categories.
- Comparing Median Filtering with other denoising techniques.
- Evaluating performance using larger datasets.
- Introducing automatic filter recommendations.
- Developing a more comprehensive image-quality dashboard.

## 16. Academic Project Information

**Project:** Digital Image Noise Reduction System Using Median Filtering

**Module:** Digital Signal Processing (DSP)

**Project Type:** Academic Group Project

**Main Programming Language:** Python

---

*Developed as part of the Digital Signal Processing academic project.*
