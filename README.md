
# ElectroAcoustic-TestLab

An automated electroacoustic measurement and testing framework for simulated hearing aid systems.

## Project Overview

ElectroAcoustic-TestLab combines digital signal processing, electroacoustic measurements, fault injection, automated testing, and continuous integration.

The project demonstrates how software-based measurement systems can support the evaluation and verification of hearing aid signal processing components.

## Key Features

- Synthetic audio signal generation
- Hearing aid amplification simulation
- Frequency-dependent gain using FFT
- Dynamic range compression
- RMS-based gain measurement
- Total Harmonic Distortion (THD) measurement
- Signal-to-Noise Ratio (SNR) measurement
- Controlled fault injection
- Automated PASS/FAIL evaluation
- CSV measurement reporting
- 14 automated unit tests
- Continuous integration with GitHub Actions

## System Architecture

```mermaid
flowchart TD
    A[Signal Generator] --> B[Hearing Aid Simulation]
    B --> C[Fault Injection]
    C --> D[Measurement Engine]
    D --> E[Gain]
    D --> F[THD]
    D --> G[SNR]
    E --> H[Fault Detection]
    F --> H
    G --> H
    H --> I[PASS / FAIL]
    I --> J[CSV Report]
```

## Measurement Methods

| Measurement | Method |
|---|---|
| RMS | Root Mean Square |
| Gain | RMS amplitude ratio in decibels |
| Frequency Response | FFT-based frequency-dependent amplification |
| THD | FFT-based harmonic analysis |
| SNR | Signal-to-noise RMS ratio |
| Compression | Threshold-based amplitude compression |

## Automated Fault Detection

The measurement pipeline evaluates simulated systems using configurable acceptance criteria.

| Parameter | Acceptance Criterion |
|---|---|
| Gain Error | <= 1 dB |
| THD | <= 3% |
| SNR | >= 20 dB |

A system passes only when all measurement criteria are satisfied.

## Experimental Results

Two simulated scenarios were evaluated: a normal system and a system with reduced gain, increased harmonic distortion, and increased noise.

| System | Gain (dB) | THD (%) | SNR (dB) | Status |
|---|---:|---:|---:|---|
| Normal | 20.00 | 1.00 | 40.00 | PASS |
| Faulty | 17.19 | 8.05 | 14.01 | FAIL |

The measurement results are automatically exported to:

`result/measurement_report.csv`

## Software Testing and Validation

The project includes 14 automated unit tests covering:

- RMS calculation
- Gain measurement
- THD measurement
- SNR measurement
- Frequency-dependent amplification
- Frequency interpolation
- Dynamic range compression
- Normal and faulty system evaluation
- Boundary conditions
- Single-fault detection

Local test results: **14/14 tests passed.**

GitHub Actions is configured to execute the test suite automatically on pushes and pull requests.

## Project Structure

```text
ElectroAcoustic-TestLab/
├── .github/
│   └── workflows/
│       └── tests.yml
├── src/
│   ├── signal_generator.py
│   ├── hearing_aid.py
│   ├── measurements.py
│   └── fault_detection.py
├── tests/
│   ├── test_measurements.py
│   ├── test_hearing_aid.py
│   └── test_fault_detection.py
├── result/
│   └── measurement_report.csv
├── main.py
├── compression_demo.py
├── thd_demo.py
├── snr_demo.py
├── fault_detection_demo.py
├── measurement_pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies

- Python 3.10
- NumPy
- SciPy
- Matplotlib
- Pytest
- Git
- GitHub Actions
- CSV Reporting

## Installation

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the automated measurement pipeline:

```bash
python measurement_pipeline.py
```

Visualize frequency response:

```bash
python main.py
```

Visualize dynamic range compression:

```bash
python compression_demo.py
```

Run THD and SNR demonstrations:

```bash
python thd_demo.py
python snr_demo.py
```

Run all automated tests:

```bash
python -m pytest tests/ -v
```

## Limitations

This project is a simulation-based engineering prototype.

- No physical hearing aid or acoustic measurement hardware is connected.
- Acceptance thresholds are illustrative and do not represent certified clinical or industrial standards.
- Compression uses a simplified sample-wise amplitude model.
- THD estimation uses harmonics 2 through 5 below the Nyquist frequency and assumes coherent sampling.
- SNR measurement requires separate access to the reference signal and noise.
- The integrated fault-injection pipeline uses fixed linear amplification.

## Future Development

- Real-time audio acquisition
- Hardware-in-the-loop testing
- Attack and release time modeling
- Automated frequency sweep measurements
- Interactive measurement dashboard
- Standard-based electroacoustic verification

## Author

**Sahar Dolatyar**

Biomedical Engineer | M.Sc. Medical Engineering Student

Friedrich-Alexander-Universität Erlangen-Nürnberg (FAU)

Research interests: Biomedical Signal Processing, Medical AI, Digital Signal Processing, and Measurement Software Development.
