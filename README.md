# Document Scanner

A Python-based document scanner built using OpenCV and image processing techniques.

This project implements a basic document-scanning pipeline that detects document boundaries, corrects perspective distortion, and generates a scanned black-and-white output.

## Features

- Image loading and preprocessing
- Grayscale conversion
- Gaussian blurring
- Canny edge detection
- Contour detection
- Document boundary detection
- Four-point perspective transformation
- Adaptive thresholding

## Technologies

- Python
- OpenCV
- NumPy
- imutils
- scikit-image

## Project Structure

```text
document-scanner/
├── pyimagesearch/
│   ├── __init__.py
│   └── transform.py
├── images/
├── scan.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd document-scanner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place your image inside the `images` directory.

Run:

```bash
python scan.py --image images/receipt.jpg
```

## Current Limitations

- Document detection depends on finding a suitable four-point contour.
- Partially occluded document boundaries can cause detection failures.
- Poor lighting and low contrast can reduce detection accuracy.
- Manual corner selection is not implemented yet.

## Development Roadmap

- [x] Basic document detection
- [x] Four-point perspective transformation
- [x] Adaptive thresholding
- [ ] Improve document boundary detection
- [ ] Handle partially occluded documents
- [ ] Implement manual corner selection
- [ ] Improve scanning quality

## Acknowledgements

This project was developed as a learning exercise based on the tutorials by Adrian Rosebrock at [PyImageSearch](https://pyimagesearch.com/).

Original tutorials:

- [4 Point OpenCV getPerspective Transform Example](https://pyimagesearch.com/2014/08/25/4-point-opencv-getperspective-transform-example/)
- [Build a Kick-Ass Mobile Document Scanner in Just 5 Minutes](https://pyimagesearch.com/2014/09/01/build-kick-ass-mobile-document-scanner-just-5-minutes/)

The document detection and transformation techniques are based on the referenced tutorials. This repository is an independent learning implementation, not an official PyImageSearch project.

## License

See the repository license for usage and redistribution terms.
