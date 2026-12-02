from pathlib import Path
from wleno.control import Board, chat, load_cases
from wleno.control.models import needle_predictor
from wleno.control.evaluation import evaluate
from wleno.control.training import read_training, train, trained_path

DATA_FILE = Path(__file__).parent / "data" / "train_examples.jsonl"
MODELS_DIR = Path(__file__).resolve().parents[2] / "models"
