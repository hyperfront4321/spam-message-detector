# Spam Message Detector

A small educational spam/not-spam text classifier with a clean Flask web interface.

## Run locally on Windows
1. Open Command Prompt in this folder.
2. Run `python -m pip install -r requirements.txt`
3. Run `python train_model.py`
4. Run `python app.py`
5. Open http://127.0.0.1:5000

## Deploy on Render
Push the contents of this folder to a GitHub repository. In Render, create a new Web Service connected to that repository. Use build command `pip install -r requirements.txt` and start command `gunicorn app:app`. The included `render.yaml` contains these settings.

## Model limitation
The included CSV is a small starter dataset for a classroom demonstration. Predictions can be wrong; it is not a production-grade spam filter. Use a larger properly licensed dataset before making accuracy claims or relying on it.
