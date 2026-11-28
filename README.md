# Aap ka Lehja: Roman Urdu Sentiment Analyzer

Pakistanis write on social media in Roman Urdu, which is Urdu typed in Latin letters. Almost no tool can read it, so a shop, a drama channel or a news page with thousands of comments has no easy way to tell if people are happy or angry. This project fills that gap. You type a Roman Urdu comment and the app tells you if it is positive, negative or neutral, with a confidence score.

## Dataset

[Aimlab/Sentiment-Analysis-Roman-Urdu](https://huggingface.co/datasets/Aimlab/Sentiment-Analysis-Roman-Urdu) on Hugging Face. It has 17,899 comments labelled pos, neg or Neutral. One row had a blank label, so I dropped it and trained on 17,898 comments. I split them 80/20 (stratified, seed 42): about 14,318 for training and 3,580 for testing.

## Model

[distilbert-base-multilingual-cased](https://huggingface.co/distilbert/distilbert-base-multilingual-cased), fine-tuned for 3 labels (0 negative, 1 neutral, 2 positive). I used the multilingual version because the English DistilBERT does not know Urdu words. Training settings: 3 epochs, batch size 16, learning rate 2e-5, max length 128, on a Kaggle T4 GPU.

The trained model is on Hugging Face: [Junaid6769/roman-urdu-sentiment](https://huggingface.co/Junaid6769/roman-urdu-sentiment). It is not in this repo because the file is about 540 MB, over GitHub's 100 MB limit.

## Test accuracy

**78.5%** on 3,580 test comments. Always guessing Neutral would give 38.5%.

| Label | Precision | Recall | F1 |
|---|---|---|---|
| Negative | 0.733 | 0.690 | 0.711 |
| Neutral | 0.866 | 0.878 | 0.872 |
| Positive | 0.735 | 0.762 | 0.748 |

Three comments from the dataset, one per label, all came out right: a complaint about the Peshawar train line (Negative), "maza a gya movie dakh k" (Positive) and "hakeqat hy" (Neutral).

## How to run it

1. Clone the repo and go into the folder:
   ```
   git clone https://github.com/applek834-commits/lehja-analyzer-.git
   cd lehja-analyzer-
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Download the trained model into a folder called `roman-urdu-sentiment`:
   ```
   pip install -U huggingface_hub
   hf download Junaid6769/roman-urdu-sentiment --local-dir roman-urdu-sentiment
   ```
4. Start the server:
   ```
   uvicorn main:app --reload
   ```
5. Open http://127.0.0.1:8000 in your browser. The API docs are at http://127.0.0.1:8000/docs.

## API

`POST /predict` with a JSON body like `{"text": "maza a gya movie dakh k"}`. It returns the label and the confidence score (and the probability of each class, if the backend includes them).

## What the page looks like

A dark page with the name آپ کا لہجہ in large Urdu script at the top. Below it is a text box with three example buttons, then a Check sentiment button. After you click, a marker sweeps across a gauge from negative to positive while the model reads, then settles on the result with the verdict, the confidence and a bar for each class. The last few checks are listed at the bottom, and you can click one to load it again.

## Files

- `main.py`: FastAPI backend that loads the model and serves the page
- `frontend/index.html`: the web page
- `roman-urdu-sentiment-training.ipynb`: the Kaggle training notebook
- `requirements.txt`: Python packages