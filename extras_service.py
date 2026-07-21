"""
Persistência (arquivo JSON) para as abas "Materiais" e "Questões" de cada
módulo do checklist.

Qualquer pessoa pode VER os itens (sem login). Para adicionar, quem cria
escolhe um nome/apelido e um PIN de 4+ dígitos; esse PIN é o que autoriza
editar ou apagar aquele item depois — ninguém mais consegue mexer nele.
Um PIN "admin" (variável de ambiente ADMIN_PIN) sempre funciona também,
pra você nunca ficar travada num item seu.
"""

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = Path(__file__).resolve().parent
MATERIALS_PATH = BASE_DIR / "data" / "materials.json"
QUESTOES_PATH = BASE_DIR / "data" / "questoes.json"


class PermissionDenied(Exception):
    """PIN errado ou ausente ao tentar editar/apagar um item de outra pessoa."""


def _load(path):
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _now():
    return datetime.now(timezone.utc).isoformat()


def _admin_pin():
    return os.environ.get("ADMIN_PIN", "").strip()


def _make_pin_hash(pin):
    pin = (pin or "").strip()
    if len(pin) < 4:
        raise ValueError("o PIN precisa ter pelo menos 4 caracteres")
    return generate_password_hash(pin)


def _check_pin(entry, pin):
    """True se o PIN bate com o dono do item, ou com o PIN admin (se configurado)."""
    pin = (pin or "").strip()
    if not pin:
        return False
    admin_pin = _admin_pin()
    if admin_pin and pin == admin_pin:
        return True
    return check_password_hash(entry.get("pin_hash", ""), pin)


def _public(entry):
    """Remove o hash do PIN antes de devolver pro cliente."""
    return {k: v for k, v in entry.items() if k != "pin_hash"}


def _public_list(items):
    return [_public(i) for i in items]


# ── Materiais ─────────────────────────────────────────────────────────────

def list_materials(module_id):
    data = _load(MATERIALS_PATH)
    return _public_list(data.get(module_id, []))


def add_material(module_id, title, author, pin, url="", note=""):
    title = (title or "").strip()
    author = (author or "").strip()
    if not title:
        raise ValueError("título é obrigatório")
    if not author:
        raise ValueError("nome/apelido é obrigatório")
    data = _load(MATERIALS_PATH)
    items = data.setdefault(module_id, [])
    entry = {
        "id": uuid.uuid4().hex[:8],
        "title": title,
        "url": (url or "").strip(),
        "note": (note or "").strip(),
        "author": author,
        "pin_hash": _make_pin_hash(pin),
        "created_at": _now(),
    }
    items.append(entry)
    _save(MATERIALS_PATH, data)
    return _public_list(items)


def edit_material(module_id, item_id, pin, title=None, url=None, note=None):
    data = _load(MATERIALS_PATH)
    items = data.get(module_id, [])
    for entry in items:
        if entry["id"] == item_id:
            if not _check_pin(entry, pin):
                raise PermissionDenied("PIN incorreto para editar este material")
            if title is not None and title.strip():
                entry["title"] = title.strip()
            if url is not None:
                entry["url"] = url.strip()
            if note is not None:
                entry["note"] = note.strip()
            _save(MATERIALS_PATH, data)
            return _public_list(items)
    raise KeyError("material não encontrado")


def delete_material(module_id, item_id, pin):
    data = _load(MATERIALS_PATH)
    items = data.get(module_id, [])
    target = next((i for i in items if i["id"] == item_id), None)
    if target is None:
        raise KeyError("material não encontrado")
    if not _check_pin(target, pin):
        raise PermissionDenied("PIN incorreto para apagar este material")
    data[module_id] = [i for i in items if i["id"] != item_id]
    _save(MATERIALS_PATH, data)
    return _public_list(data[module_id])


# ── Questões ──────────────────────────────────────────────────────────────

def list_questoes(module_id):
    data = _load(QUESTOES_PATH)
    return _public_list(data.get(module_id, []))


def add_questao(module_id, question, author, pin, answer="", url=""):
    question = (question or "").strip()
    author = (author or "").strip()
    if not question:
        raise ValueError("pergunta é obrigatória")
    if not author:
        raise ValueError("nome/apelido é obrigatório")
    data = _load(QUESTOES_PATH)
    items = data.setdefault(module_id, [])
    entry = {
        "id": uuid.uuid4().hex[:8],
        "question": question,
        "answer": (answer or "").strip(),
        "url": (url or "").strip(),
        "author": author,
        "pin_hash": _make_pin_hash(pin),
        "created_at": _now(),
    }
    items.append(entry)
    _save(QUESTOES_PATH, data)
    return _public_list(items)


def edit_questao(module_id, item_id, pin, question=None, answer=None, url=None):
    data = _load(QUESTOES_PATH)
    items = data.get(module_id, [])
    for entry in items:
        if entry["id"] == item_id:
            if not _check_pin(entry, pin):
                raise PermissionDenied("PIN incorreto para editar esta questão")
            if question is not None and question.strip():
                entry["question"] = question.strip()
            if answer is not None:
                entry["answer"] = answer.strip()
            if url is not None:
                entry["url"] = url.strip()
            _save(QUESTOES_PATH, data)
            return _public_list(items)
    raise KeyError("questão não encontrada")


def delete_questao(module_id, item_id, pin):
    data = _load(QUESTOES_PATH)
    items = data.get(module_id, [])
    target = next((i for i in items if i["id"] == item_id), None)
    if target is None:
        raise KeyError("questão não encontrada")
    if not _check_pin(target, pin):
        raise PermissionDenied("PIN incorreto para apagar esta questão")
    data[module_id] = [i for i in items if i["id"] != item_id]
    _save(QUESTOES_PATH, data)
    return _public_list(data[module_id])
