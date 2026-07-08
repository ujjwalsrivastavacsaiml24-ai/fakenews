# Fake News Detection

A machine learning project for binary classification of fake and real news using LSTM with attention mechanism.

## Project Overview

This project implements a deep learning model to detect fake news statements using:
- **LSTM (Long Short-Term Memory)** layers for sequential text processing
- **Additive Attention Mechanism** to identify important words for classification
- **TensorFlow/Keras** backend for efficient training and inference

### Model Architecture

```
Input (text) → Tokenization & Padding → Embedding → LSTM → Attention → Dense → Sigmoid → Output
```

- **Embedding Dimension**: 100
- **LSTM Units**: 128
- **Sequence Length**: 100 tokens
- **Vocabulary Size**: 20,000 tokens
- **Output**: Binary classification (0: real, 1: fake)

## Dataset

The project uses three TSV files:
- `data/train.tsv` - Training set (~10K samples)
- `data/valid.tsv` - Validation set (~1.3K samples)
- `data/test.tsv` - Test set (~1.3K samples)

Each file contains `(label, statement)` pairs.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ujjwalsrivastavacsaiml24-ai/fakenews.git
   cd fakenews
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Notebook

1. Start Jupyter:
   ```bash
   jupyter notebook
   ```

2. Open `fake_news.ipynb` and run cells sequentially.

The notebook performs:
- Data loading and preprocessing (stopword removal, lowercasing)
- Text tokenization and sequence padding
- Model training with early stopping
- Evaluation on test set
- Attention weight visualization on sample predictions

## Results

The model achieves (on test set, after 1 epoch):
- **Accuracy**: 56.35%
- **Precision**: 56.35%
- **Recall**: 100% (detects most fake news)
- **F1-score**: 0.7208

## Project Structure

```
fakenews/
├── fake_news.ipynb        # Main notebook (preprocessing, training, evaluation)
├── requirements.txt       # Python package dependencies
├── data/
│   ├── train.tsv         # Training data
│   ├── valid.tsv         # Validation data
│   └── test.tsv          # Test data
├── scripts/
│   └── clear_notebook_outputs.py  # Utility to strip notebook outputs
└── README.md             # This file
```

## Dependencies

See `requirements.txt` for exact versions. Core packages:
- `tensorflow-cpu` / `keras` - Deep learning framework
- `numpy`, `pandas` - Data processing
- `scikit-learn` - ML metrics
- `nltk` - Natural language preprocessing
- `matplotlib`, `seaborn` - Visualization

## Notes

- Keras backend is set to **TensorFlow** (see notebook imports)
- NumPy 2.x compatibility shim applied in the notebook for `pad_sequences`
- Attention weights can be visualized to interpret model predictions
- Model is not yet saved to disk; extend the notebook with `model.save()` for checkpoint support

## License

Public repository for educational purposes.