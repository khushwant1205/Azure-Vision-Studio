
# Azure Vision Studio

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft%20Azure-0078D4?style=flat-square)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-5C3EE8?style=flat-square)
![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white)

## Overview

Azure Vision Studio is a collection of cloud-based
computer vision experiments using Microsoft Azure
Computer Vision services and Python.

The project explores automated image understanding,
text extraction, object detection and image processing.

## Features

- Image captioning and description generation
- Automatic image tagging
- Object detection
- Optical Character Recognition (OCR)
- Thumbnail generation
- BiRefNet-based portrait segmentation experiments
- Experimental web interface

## Architecture

```mermaid
flowchart LR
    A[Input Image] --> B[Python Processing Module]
    B --> C[Azure Computer Vision]
    C --> D[Captions and Tags]
    C --> E[Detected Objects]
    C --> F[Extracted Text]
    B --> G[ONNX Portrait Segmentation]
```

## Technology Stack

- Python
- Microsoft Azure Computer Vision
- Azure Image Analysis SDK
- Azure REST APIs
- Pillow
- NumPy
- ONNX Runtime
- HTML, CSS and JavaScript

## Repository Structure

```text
Azure-Vision-Studio/
├── FacePotrait/
│   ├── birefnet.py
│   └── program.py
├── Generate thumbnail.py
├── OCR.py
├── ObjectDetection.py
├── Retrieve image descriptions.py
├── Retrieve image tags.py
├── ocr1.py
├── index.html
├── scripts.jsx
├── styles.css
└── README.md
```

## Installation

```bash
git clone https://github.com/khushwant1205/Azure-Vision-Studio.git
cd Azure-Vision-Studio
python3 -m venv .venv
source .venv/bin/activate
```

Install the initial dependencies:

```bash
pip install azure-ai-vision-imageanalysis \
azure-cognitiveservices-vision-computervision \
azure-core msrest requests pillow numpy onnxruntime
```

## Azure Configuration

Create an Azure Computer Vision resource and obtain
the service endpoint and API key.

Configure the credentials locally according to the
requirements of the individual Python scripts.

Never commit API keys to version control.

## Usage

The repository currently contains standalone computer
vision experiments.

Example:

```bash
python OCR.py
python ObjectDetection.py
```

Configure the required image paths and Azure
credentials before running each script.

The portrait segmentation experiments may also
require external ONNX model weights.

## Limitations

- Azure features require valid cloud credentials.
- Individual scripts may require separate configuration.
- Cloud API usage may incur charges.
- The web interface and image processing modules
  require further integration.

## Future Improvements

- Standardize Azure SDK usage.
- Consolidate scripts into reusable modules.
- Build a unified web application.
- Add automated testing and API error handling.
- Support batch image processing.

## Author

Khushwant Padarthi

[GitHub](https://github.com/khushwant1205) |
[LinkedIn](https://www.linkedin.com/in/padarthi-khushwant/)
