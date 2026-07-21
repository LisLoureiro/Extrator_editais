"""
Configuração simples do app (por enquanto, só a data da prova) e cálculo
do ritmo diário necessário pra terminar o checklist a tempo.
"""

import json
import math
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "data" / "config.json"

DEFAULTS = {"exam_date": None}


def load_config():
    if not CONFIG_PATH.exists():
        return dict(DEFAULTS)
    with open(CONFIG_PATH, encoding="utf-8") as f:
        data = json.load(f)
    return {**DEFAULTS, **data}


def save_config(config):
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def set_exam_date(date_str):
    """date_str no formato 'YYYY-MM-DD', ou None/"" pra remover a data."""
    date_str = (date_str or "").strip() or None
    if date_str:
        date.fromisoformat(date_str)  # valida o formato, levanta ValueError se inválido
    config = load_config()
    config["exam_date"] = date_str
    save_config(config)
    return config


def compute_pace(total, done):
    """Com base na data da prova (se configurada), quantos itens por dia
    são necessários pra zerar o checklist a tempo."""
    config = load_config()
    exam_date_str = config.get("exam_date")
    remaining_items = max(total - done, 0)

    if not exam_date_str:
        return {
            "exam_date": None,
            "remaining_days": None,
            "remaining_items": remaining_items,
            "daily_target": 1 if remaining_items else 0,
            "status": "sem_data",
        }

    exam_date = date.fromisoformat(exam_date_str)
    remaining_days = (exam_date - date.today()).days

    if remaining_items == 0:
        daily_target = 0
        status = "concluido"
    elif remaining_days <= 0:
        daily_target = remaining_items
        status = "atrasado" if remaining_days < 0 else "hoje_e_a_prova"
    else:
        daily_target = max(math.ceil(remaining_items / remaining_days), 1)
        status = "no_ritmo"

    return {
        "exam_date": exam_date_str,
        "remaining_days": remaining_days,
        "remaining_items": remaining_items,
        "daily_target": daily_target,
        "status": status,
    }
