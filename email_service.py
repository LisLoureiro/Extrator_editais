"""
Lógica de progresso (quais são os próximos tópicos não concluídos, no
ritmo necessário pra chegar zerado até a data da prova) e envio do e-mail
diário de estudo para o CPA Anbima.
"""

import json
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

from config_service import compute_pace

BASE_DIR = Path(__file__).resolve().parent
TOPICS_PATH = BASE_DIR / "data" / "topics.json"
PROGRESS_PATH = BASE_DIR / "data" / "progress.json"


def load_topics():
    with open(TOPICS_PATH, encoding="utf-8") as f:
        return json.load(f)


def load_progress():
    if not PROGRESS_PATH.exists():
        return {}
    with open(PROGRESS_PATH, encoding="utf-8") as f:
        return json.load(f)


def save_progress(progress):
    PROGRESS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(PROGRESS_PATH, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)


def flatten_items(topics):
    """Devolve a lista de itens na mesma ordem em que aparecem no checklist,
    cada um enriquecido com o contexto do módulo e do grupo."""
    flat = []
    for module in topics:
        for group in module["groups"]:
            for item in group["items"]:
                flat.append(
                    {
                        "id": item["id"],
                        "text": item["text"],
                        "module_id": module["id"],
                        "module_label": module["label"],
                        "module_color": module["color"],
                        "group_num": group["num"],
                        "group_label": group["label"],
                    }
                )
    return flat


def compute_stats(topics, progress):
    flat = flatten_items(topics)
    total = len(flat)
    done = sum(1 for item in flat if progress.get(item["id"]))
    pct = round(done / total * 100) if total else 0
    return {"total": total, "done": done, "pct": pct}


def get_next_topics(n=1, topics=None, progress=None):
    """Retorna até n itens ainda não concluídos, na ordem do programa
    (módulo -> grupo -> item)."""
    topics = topics if topics is not None else load_topics()
    progress = progress if progress is not None else load_progress()
    result = []
    for item in flatten_items(topics):
        if not progress.get(item["id"]):
            result.append(item)
            if len(result) >= n:
                break
    return result


def get_next_topic(topics=None, progress=None):
    """Compatibilidade: só o primeiro próximo tópico, ou None se acabou."""
    items = get_next_topics(1, topics, progress)
    return items[0] if items else None


def get_today_plan(topics=None, progress=None):
    """Combina progresso + ritmo (config_service) pra decidir quantos e
    quais tópicos entram no e-mail/banner de hoje."""
    topics = topics if topics is not None else load_topics()
    progress = progress if progress is not None else load_progress()
    stats = compute_stats(topics, progress)
    pace = compute_pace(stats["total"], stats["done"])
    target = pace["daily_target"] or 1
    next_topics = get_next_topics(target, topics, progress)
    return {"stats": stats, "pace": pace, "next_topics": next_topics}


def _pace_line_text(pace):
    if pace["exam_date"] is None:
        return ""
    days = pace["remaining_days"]
    if pace["status"] == "concluido":
        return "Checklist zerado — hora de revisar e fazer simulados!\n"
    if pace["status"] == "atrasado":
        return f"⚠️ A prova é em {days} dia(s) (já passou da data prevista de término no ritmo atual).\n"
    if pace["status"] == "hoje_e_a_prova":
        return "⚠️ A prova é hoje ou amanhã — foco total no que restou!\n"
    return f"Faltam {days} dia(s) pra prova · ritmo necessário: {pace['daily_target']} tópico(s)/dia.\n"


def _pace_line_html(pace):
    if pace["exam_date"] is None:
        return ""
    days = pace["remaining_days"]
    if pace["status"] == "concluido":
        text = "Checklist zerado — hora de revisar e fazer simulados! 🎉"
    elif pace["status"] in ("atrasado", "hoje_e_a_prova"):
        text = f"⚠️ Faltam {days} dia(s) pra prova — ritmo apertado, dá pra ir mais de um por dia."
    else:
        text = f"Faltam <strong>{days}</strong> dia(s) pra prova · ritmo necessário: <strong>{pace['daily_target']}</strong> tópico(s)/dia."
    return f'<p style="font-size:12px;color:#29506F;margin:0 0 10px">{text}</p>'


def _build_email(next_topics, stats, pace):
    if not next_topics:
        subject = "🎉 Parabéns! Você concluiu todo o programa do CPA"
        text = (
            "Você marcou todos os tópicos do programa CPA Anbima como "
            "concluídos. Hora de revisar e fazer simulados!"
        )
        html = f"<p>{text}</p>"
        return subject, text, html

    if len(next_topics) == 1:
        subject = f"📘 CPA hoje: {next_topics[0]['text'][:60]}"
    else:
        subject = f"📘 CPA hoje: {len(next_topics)} tópicos pra manter o ritmo"

    lines = [_pace_line_text(pace), "Tópicos de hoje:\n"]
    for t in next_topics:
        lines.append(f"\n{t['module_label']}\n{t['group_num']} · {t['group_label']}\n[{t['id']}] {t['text']}\n")
    lines.append(f"\nProgresso atual: {stats['done']}/{stats['total']} tópicos ({stats['pct']}%)\n")
    text = "".join(lines)

    app_url = os.environ.get("APP_URL", "")
    link_html = f'<p><a href="{app_url}">Abrir checklist</a></p>' if app_url else ""

    items_html = "".join(
        f"""
        <div style="background:#f9fafb;border:1px solid #e5e7eb;border-radius:10px;padding:14px 16px;margin-bottom:10px">
          <p style="font-size:11px;letter-spacing:.05em;text-transform:uppercase;color:#6b7280;margin:0 0 3px">
            {t['module_label']} · {t['group_num']}
          </p>
          <p style="font-size:14px;font-weight:600;margin:0 0 2px;color:#111827">{t['text']}</p>
          <p style="font-size:11px;color:#9ca3af;font-family:monospace;margin:0">{t['id']}</p>
        </div>"""
        for t in next_topics
    )

    html = f"""
    <div style="font-family:-apple-system,Segoe UI,Roboto,sans-serif;max-width:520px">
      {_pace_line_html(pace)}
      {items_html}
      <p style="font-size:13px;color:#6b7280;margin:12px 0 4px">
        Progresso atual: <strong>{stats['done']}/{stats['total']}</strong> tópicos ({stats['pct']}%)
      </p>
      {link_html}
    </div>
    """
    return subject, text, html


def send_daily_email():
    """Monta e envia o e-mail com os tópicos de hoje (1 ou mais, dependendo
    do ritmo configurado). Lê configuração do e-mail a partir de variáveis
    de ambiente."""
    plan = get_today_plan()

    subject, text, html = _build_email(plan["next_topics"], plan["stats"], plan["pace"])

    host = os.environ["EMAIL_HOST"]
    port = int(os.environ.get("EMAIL_PORT", "587"))
    user = os.environ["EMAIL_USER"]
    password = os.environ["EMAIL_PASSWORD"]
    to_addr = os.environ["EMAIL_TO"]
    from_addr = os.environ.get("EMAIL_FROM", user)

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = from_addr
    msg["To"] = to_addr
    msg.attach(MIMEText(text, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))

    with smtplib.SMTP(host, port) as server:
        server.starttls()
        server.login(user, password)
        server.sendmail(from_addr, [to_addr], msg.as_string())

    return {"subject": subject, "next_topics": plan["next_topics"]}


if __name__ == "__main__":
    # Permite testar rapidamente: python email_service.py
    result = send_daily_email()
    print("E-mail enviado:", result["subject"])
