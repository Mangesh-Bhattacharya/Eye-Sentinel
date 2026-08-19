# EyeSentinel

A small desktop application for ocular (eye) biometric recognition, built as a learning
project exploring classical computer-vision feature extraction and biometric matching.

**What it actually does:**
- Detects eyes in an image using OpenCV's Haar Cascade classifier
- Extracts Local Binary Pattern (LBP) texture features from the detected eye region
- Trains/uses a K-Nearest-Neighbors classifier to match a feature vector against known
  identities
- Stores feature vectors locally in a SQLite database (`data/criminal_eye_db.db` — the
  filename is a holdover from an earlier "law enforcement" framing this README no longer
  claims; the schema just stores an integer ID + feature vector, nothing more)
- Provides a Tkinter desktop GUI (`gui/dashboard.py`) for interacting with the above

> **Known bug:** `app/recognition.py` saves/loads the trained model as a bare relative path
> (`open('knn_model.pkl', ...)`), not `models/knn_model.pkl` — so it only finds the committed
> model if the app happens to be run from inside `models/`. Worth fixing to use an absolute
> path relative to the module file.

This is a self-contained local demo — there is no cloud backend, no network API, no
encryption layer, and no integration with any external database or agency. It's a portfolio
project demonstrating classical (non-deep-learning) biometric feature extraction and
matching, not a deployed or production biometric system.

## ⚠️ Ethical note

Biometric identification (including eye/iris-based recognition) is sensitive technology with
real potential for misuse in surveillance and profiling contexts. This project is for
personal learning and portfolio purposes only — it has not been validated for accuracy,
fairness, or robustness, and should not be used to make real identification or access-control
decisions about real people.

## Project Structure

```
Eye-Sentinel/
├── app/
│   ├── detection.py         # Haar Cascade eye detection (OpenCV)
│   ├── feature_extraction.py
│   ├── recognition.py       # LBP feature extraction + KNN training/inference
│   ├── database.py          # SQLite storage for feature vectors
│   └── utils.py
├── gui/
│   └── dashboard.py         # Tkinter desktop UI
├── data/
│   └── criminal_eye_db.db   # Local SQLite database (empty by default)
├── models/
│   └── knn_model.pkl        # Trained KNN classifier
├── tests/
│   ├── test_detection.py
│   └── test_recognition.py
└── main.py                  # Entry point — launches the Tkinter GUI
```

## Installation

```bash
git clone https://github.com/Mangesh-Bhattacharya/Eye-Sentinel.git
cd Eye-Sentinel
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

This launches the Tkinter desktop GUI, from which you can capture/load an eye image, run
detection + feature extraction, and train or query the KNN model.

## Contributing

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/YourFeature`).
3. Commit your changes.
4. Open a pull request.

## License

MIT License — see [LICENSE](LICENSE).

## Contact

- Author: [Mangesh Bhattacharya](https://www.linkedin.com/in/mangesh-bhattacharya-597158130/)
- Issues: [GitHub Issues](https://github.com/Mangesh-Bhattacharya/Eye-Sentinel/issues)
