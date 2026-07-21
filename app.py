import json
import logging
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from config_service import compute_pace, load_config, set_exam_date
from email_service import (
    compute_stats,
    get_next_topics,
    get_today_plan,
    load_progress,
    load_topics,
    save_progress,
    send_daily_email,
)
from extras_service import (
    PermissionDenied,
    add_material,
    add_questao,
    delete_material,
    delete_questao,
    edit_material,
    edit_questao,
    list_materials,
    list_questoes,
)
from resumos import get_resumo

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("cpa-app")

app = Flask(__name__)


@app.route("/")
def landing():
    topics = load_topics()
    total = sum(len(g["items"]) for m in topics for g in m["groups"])
    return render_template("landing.html", total_topics=total)


@app.route("/checklist")
def index():
    topics = load_topics()
    progress = load_progress()
    return render_template(
        "index.html",
        topics_json=json.dumps(topics, ensure_ascii=False),
        progress_json=json.dumps(progress, ensure_ascii=False),
    )


# ── Progresso ──────────────────────────────────────────────────────────────

@app.route("/api/progress", methods=["GET"])
def api_get_progress():
    topics = load_topics()
    progress = load_progress()
    stats = compute_stats(topics, progress)
    pace = compute_pace(stats["total"], stats["done"])
    return jsonify({"progress": progress, "stats": stats, "pace": pace})


@app.route("/api/progress/toggle", methods=["POST"])
def api_toggle_progress():
    body = request.get_json(force=True) or {}
    item_id = body.get("id")
    checked = bool(body.get("checked"))
    if not item_id:
        return jsonify({"error": "id é obrigatório"}), 400

    progress = load_progress()
    progress[item_id] = checked
    save_progress(progress)

    topics = load_topics()
    stats = compute_stats(topics, progress)
    pace = compute_pace(stats["total"], stats["done"])
    return jsonify({"progress": progress, "stats": stats, "pace": pace})


@app.route("/api/progress/reset", methods=["POST"])
def api_reset_progress():
    save_progress({})
    topics = load_topics()
    stats = compute_stats(topics, {})
    pace = compute_pace(stats["total"], stats["done"])
    return jsonify({"progress": {}, "stats": stats, "pace": pace})


@app.route("/api/next-topics", methods=["GET"])
def api_next_topics():
    plan = get_today_plan()
    return jsonify(
        {
            "next_topics": plan["next_topics"],
            "stats": plan["stats"],
            "pace": plan["pace"],
        }
    )


# ── Configuração (data da prova / ritmo) ──────────────────────────────────

@app.route("/api/config", methods=["GET"])
def api_get_config():
    config = load_config()
    topics = load_topics()
    progress = load_progress()
    stats = compute_stats(topics, progress)
    pace = compute_pace(stats["total"], stats["done"])
    return jsonify({"config": config, "pace": pace})


@app.route("/api/config", methods=["POST"])
def api_set_config():
    body = request.get_json(force=True) or {}
    try:
        config = set_exam_date(body.get("exam_date"))
    except ValueError:
        return jsonify({"error": "data inválida — use o formato AAAA-MM-DD"}), 400
    topics = load_topics()
    progress = load_progress()
    stats = compute_stats(topics, progress)
    pace = compute_pace(stats["total"], stats["done"])
    return jsonify({"config": config, "pace": pace})


# ── Resumo por módulo ──────────────────────────────────────────────────────

@app.route("/api/resumo/<module_id>", methods=["GET"])
def api_resumo(module_id):
    return jsonify({"html": get_resumo(module_id)})


# ── Materiais (aba "Materiais" de cada módulo) ────────────────────────────
# Qualquer um pode ver. Pra criar, precisa de nome + PIN; pra editar/apagar,
# só com o mesmo PIN (ou o PIN admin).

@app.route("/api/materials/<module_id>", methods=["GET"])
def api_list_materials(module_id):
    return jsonify({"items": list_materials(module_id)})


@app.route("/api/materials/<module_id>", methods=["POST"])
def api_add_material(module_id):
    body = request.get_json(force=True) or {}
    try:
        items = add_material(
            module_id,
            title=body.get("title", ""),
            author=body.get("author", ""),
            pin=body.get("pin", ""),
            url=body.get("url", ""),
            note=body.get("note", ""),
        )
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"items": items})


@app.route("/api/materials/<module_id>/<item_id>", methods=["PUT"])
def api_edit_material(module_id, item_id):
    body = request.get_json(force=True) or {}
    try:
        items = edit_material(
            module_id,
            item_id,
            pin=body.get("pin", ""),
            title=body.get("title"),
            url=body.get("url"),
            note=body.get("note"),
        )
    except PermissionDenied as exc:
        return jsonify({"error": str(exc)}), 403
    except KeyError as exc:
        return jsonify({"error": str(exc)}), 404
    return jsonify({"items": items})


@app.route("/api/materials/<module_id>/<item_id>", methods=["DELETE"])
def api_delete_material(module_id, item_id):
    pin = request.args.get("pin", "") or (request.get_json(silent=True) or {}).get("pin", "")
    try:
        items = delete_material(module_id, item_id, pin)
    except PermissionDenied as exc:
        return jsonify({"error": str(exc)}), 403
    except KeyError as exc:
        return jsonify({"error": str(exc)}), 404
    return jsonify({"items": items})


# ── Questões (aba "Questões" de cada módulo) ──────────────────────────────

@app.route("/api/questoes/<module_id>", methods=["GET"])
def api_list_questoes(module_id):
    return jsonify({"items": list_questoes(module_id)})


@app.route("/api/questoes/<module_id>", methods=["POST"])
def api_add_questao(module_id):
    body = request.get_json(force=True) or {}
    try:
        items = add_questao(
            module_id,
            question=body.get("question", ""),
            author=body.get("author", ""),
            pin=body.get("pin", ""),
            answer=body.get("answer", ""),
            url=body.get("url", ""),
        )
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify({"items": items})


@app.route("/api/questoes/<module_id>/<item_id>", methods=["PUT"])
def api_edit_questao(module_id, item_id):
    body = request.get_json(force=True) or {}
    try:
        items = edit_questao(
            module_id,
            item_id,
            pin=body.get("pin", ""),
            question=body.get("question"),
            answer=body.get("answer"),
            url=body.get("url"),
        )
    except PermissionDenied as exc:
        return jsonify({"error": str(exc)}), 403
    except KeyError as exc:
        return jsonify({"error": str(exc)}), 404
    return jsonify({"items": items})


@app.route("/api/questoes/<module_id>/<item_id>", methods=["DELETE"])
def api_delete_questao(module_id, item_id):
    pin = request.args.get("pin", "") or (request.get_json(silent=True) or {}).get("pin", "")
    try:
        items = delete_questao(module_id, item_id, pin)
    except PermissionDenied as exc:
        return jsonify({"error": str(exc)}), 403
    except KeyError as exc:
        return jsonify({"error": str(exc)}), 404
    return jsonify({"items": items})


# ── E-mail ───────────────────────────────────────────────────────────────

@app.route("/api/send-test-email", methods=["POST"])
def api_send_test_email():
    """Dispara o envio do e-mail imediatamente, pra testar a configuração
    de SMTP sem precisar esperar o horário agendado."""
    try:
        result = send_daily_email()
        return jsonify({"ok": True, "subject": result["subject"]})
    except Exception as exc:  # noqa: BLE001
        logger.exception("Falha ao enviar e-mail de teste")
        return jsonify({"ok": False, "error": str(exc)}), 500


def _start_scheduler():
    """Agenda o envio diário do e-mail usando APScheduler, direto dentro do
    processo Flask — sem precisar de um serviço de cron separado."""
    if os.environ.get("DISABLE_SCHEDULER") == "1":
        logger.info("Agendador desativado (DISABLE_SCHEDULER=1)")
        return

    from apscheduler.schedulers.background import BackgroundScheduler

    hour = int(os.environ.get("SEND_HOUR", "7"))
    minute = int(os.environ.get("SEND_MINUTE", "0"))
    tz = os.environ.get("TZ", "America/Sao_Paulo")

    scheduler = BackgroundScheduler(timezone=tz)

    def job():
        try:
            result = send_daily_email()
            logger.info("E-mail diário enviado: %s", result["subject"])
        except Exception:
            logger.exception("Falha ao enviar e-mail diário")

    scheduler.add_job(job, "cron", hour=hour, minute=minute, id="daily-email")
    scheduler.start()
    logger.info("Agendador iniciado — envio diário às %02d:%02d (%s)", hour, minute, tz)


_start_scheduler()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
