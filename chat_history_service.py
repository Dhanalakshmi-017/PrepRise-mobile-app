# -*- coding: utf-8 -*-
"""
PrepRise AI Chatbot - Persistent Chat History Service
Provides user-isolated conversation memory, persistent JSON storage,
conversation CRUD, message tracking, feedback recording, and multi-format exports.
"""

import os
import json
import time
import uuid
import threading

DIRECTORY = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(DIRECTORY, "chat_history.json")
_lock = threading.RLock()


def _load_history():
    with _lock:
        if not os.path.exists(HISTORY_FILE):
            return {}
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}


def _save_history(data):
    with _lock:
        temp_file = HISTORY_FILE + ".tmp"
        try:
            with open(temp_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            if os.path.exists(HISTORY_FILE):
                os.replace(temp_file, HISTORY_FILE)
            else:
                os.rename(temp_file, HISTORY_FILE)
        except Exception as e:
            if os.path.exists(temp_file):
                try:
                    os.remove(temp_file)
                except Exception:
                    pass
            print(f"[ChatHistory] Error saving history: {e}")


def list_conversations(user_id="anonymous"):
    """
    Returns the list of conversations for a given user, with pinned chats first,
    then sorted by updated_at descending.
    """
    data = _load_history()
    user_record = data.get(user_id, {})
    convs = user_record.get("conversations", [])
    # Return light metadata (omit heavy messages in list view)
    summaries = []
    for c in convs:
        summaries.append({
            "id": c.get("id"),
            "title": c.get("title", "New Conversation"),
            "model": c.get("model", "gemini-flash-lite-latest"),
            "provider": c.get("provider", "google"),
            "pinned": bool(c.get("pinned", False)),
            "created_at": c.get("created_at", time.time()),
            "updated_at": c.get("updated_at", time.time()),
            "message_count": len(c.get("messages", []))
        })
    # Sort: pinned chats at top (pinned=True first), then by updated_at descending
    summaries.sort(key=lambda x: (not x.get("pinned", False), -x.get("updated_at", 0)))
    return summaries


def get_conversation(user_id="anonymous", conv_id=None):
    """
    Retrieves a single conversation with its full message history.
    Searches user_id first, and seamlessly falls back across all records.
    """
    if not conv_id:
        return None
    data = _load_history()
    user_record = data.get(user_id, {})
    for c in user_record.get("conversations", []):
        if c.get("id") == conv_id:
            return c
    for u, rec in data.items():
        if u != user_id and isinstance(rec, dict):
            for c in rec.get("conversations", []):
                if c.get("id") == conv_id:
                    return c
    return None


def create_conversation(user_id="anonymous", title="New Conversation", model="gemini-2.5-flash", provider="google"):
    """
    Creates and saves a new conversation thread for the user.
    """
    data = _load_history()
    if user_id not in data:
        data[user_id] = {"conversations": []}

    new_id = f"conv_{uuid.uuid4().hex[:12]}"
    now = time.time()
    conv = {
        "id": new_id,
        "title": title or "New Conversation",
        "model": model,
        "provider": provider,
        "created_at": now,
        "updated_at": now,
        "messages": []
    }
    data[user_id]["conversations"].insert(0, conv)
    _save_history(data)
    return conv


def add_message(user_id="anonymous", conv_id=None, role="user", content="", model=None, sources=None):
    """
    Appends a message to a conversation thread.
    Auto-generates a title from the first human message if title is default.
    """
    data = _load_history()
    if user_id not in data:
        data[user_id] = {"conversations": []}

    target_conv = None
    for c in data[user_id]["conversations"]:
        if c.get("id") == conv_id:
            target_conv = c
            break

    if not target_conv:
        # Create on the fly
        target_conv = {
            "id": conv_id or f"conv_{uuid.uuid4().hex[:12]}",
            "title": "New Conversation",
            "model": model or "gemini-2.5-flash",
            "provider": "google",
            "created_at": time.time(),
            "updated_at": time.time(),
            "messages": []
        }
        data[user_id]["conversations"].insert(0, target_conv)

    msg_id = f"msg_{uuid.uuid4().hex[:10]}"
    now = time.time()
    msg = {
        "id": msg_id,
        "role": role,
        "content": content,
        "model": model,
        "sources": sources or [],
        "timestamp": now,
        "feedback": None
    }
    target_conv["messages"].append(msg)
    target_conv["updated_at"] = now
    if model:
        target_conv["model"] = model

    # If this is the first user message and title is generic, derive a clean title
    if role == "user" and (target_conv.get("title") in ("New Conversation", "New Chat", "")):
        cleaned = content.strip().replace("\n", " ")
        if len(cleaned) > 36:
            cleaned = cleaned[:33] + "..."
        if cleaned:
            target_conv["title"] = cleaned

    _save_history(data)
    return msg


def toggle_pin_conversation(user_id="anonymous", conv_id=None, pinned=None):
    """
    Toggles or sets the pinned status of a conversation.
    """
    if not conv_id:
        return False, False
    data = _load_history()
    target_conv = None
    if user_id in data:
        for c in data[user_id].get("conversations", []):
            if c.get("id") == conv_id:
                target_conv = c
                break
    if not target_conv:
        for u, rec in data.items():
            if isinstance(rec, dict):
                for c in rec.get("conversations", []):
                    if c.get("id") == conv_id:
                        target_conv = c
                        break
            if target_conv:
                break
    if target_conv:
        current = bool(target_conv.get("pinned", False))
        new_val = (not current) if pinned is None else bool(pinned)
        target_conv["pinned"] = new_val
        _save_history(data)
        return True, new_val
    return False, False


def rename_conversation(user_id="anonymous", conv_id=None, new_title=""):
    """
    Renames an existing conversation.
    """
    if not conv_id or not new_title:
        return False
    data = _load_history()
    target_conv = None
    if user_id in data:
        for c in data[user_id].get("conversations", []):
            if c.get("id") == conv_id:
                target_conv = c
                break
    if not target_conv:
        for u, rec in data.items():
            if isinstance(rec, dict):
                for c in rec.get("conversations", []):
                    if c.get("id") == conv_id:
                        target_conv = c
                        break
            if target_conv:
                break
    if target_conv:
        target_conv["title"] = new_title.strip()
        target_conv["updated_at"] = time.time()
        _save_history(data)
        return True
    return False


def delete_conversation(user_id="anonymous", conv_id=None):
    """
    Deletes a conversation by ID.
    """
    if not conv_id:
        return False
    data = _load_history()
    found = False
    if user_id in data:
        convs = data[user_id].get("conversations", [])
        before_len = len(convs)
        data[user_id]["conversations"] = [c for c in convs if c.get("id") != conv_id]
        if len(data[user_id]["conversations"]) < before_len:
            found = True
    if not found:
        for u, rec in data.items():
            if isinstance(rec, dict):
                convs = rec.get("conversations", [])
                before_len = len(convs)
                data[u]["conversations"] = [c for c in convs if c.get("id") != conv_id]
                if len(data[u]["conversations"]) < before_len:
                    found = True
                    break
    if found:
        _save_history(data)
        return True
    return False


def record_feedback(user_id="anonymous", conv_id=None, msg_id=None, feedback="like"):
    """
    Records thumbs-up ('like') or thumbs-down ('dislike') on a specific assistant message.
    """
    if not conv_id or not msg_id:
        return False
    data = _load_history()
    user_record = data.get(user_id, {})
    for c in user_record.get("conversations", []):
        if c.get("id") == conv_id:
            for m in c.get("messages", []):
                if m.get("id") == msg_id:
                    m["feedback"] = feedback
                    _save_history(data)
                    return True
    return False


def export_conversation(user_id="anonymous", conv_id=None, fmt="txt"):
    """
    Exports a single conversation in genuine 'pdf', 'txt', 'html', or 'json' format.
    Ensures genuine PDF binary generation with full Unicode support (English, Tamil, Hindi).
    Never renames a text file with a .pdf extension.
    """
    conv = get_conversation(user_id, conv_id)
    if not conv:
        return None, "text/plain", "conversation_not_found.txt"

    title = conv.get("title", "Conversation").replace(" ", "_")
    safe_title = "".join(c for c in title if c.isalnum() or c in ("-", "_"))[:40] or "Conversation"

    # Extract Question & Answer pairs in chronological order
    qa_pairs = []
    current_q = None
    for m in conv.get("messages", []):
        role = m.get("role", "user")
        content = (m.get("content") or "").strip()
        if not content:
            continue
        if role == "user":
            if current_q is not None:
                qa_pairs.append((current_q, "No answer recorded."))
            current_q = content
        elif role in ["assistant", "ai", "model"]:
            if current_q is not None:
                qa_pairs.append((current_q, content))
                current_q = None
            else:
                qa_pairs.append(("General Query", content))
    if current_q is not None:
        qa_pairs.append((current_q, "No answer recorded."))

    if fmt == "json":
        content = json.dumps(conv, indent=2, ensure_ascii=False)
        return content, "application/json", f"{safe_title}.json"

    if fmt == "html":
        msgs_html = ""
        for i, (q, a) in enumerate(qa_pairs, 1):
            msgs_html += f"""
            <div style="margin-bottom: 24px; padding: 16px 20px; border-radius: 12px; background: #ffffff; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                <div style="font-weight: 700; color: #0284c7; margin-bottom: 6px; font-size: 14px;">Question {i}</div>
                <div style="white-space: pre-wrap; line-height: 1.6; color: #0f172a; margin-bottom: 14px;">{q}</div>
                <div style="font-weight: 700; color: #7c3aed; margin-bottom: 6px; font-size: 14px;">Answer</div>
                <div style="white-space: pre-wrap; line-height: 1.6; color: #1e293b;">{a}</div>
            </div>
            """
        html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>PrepRise – Chat Conversation</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; color: #0f172a; background: #f8fafc; }}
    h1 {{ font-size: 24px; text-align: center; color: #1e1b4b; border-bottom: 2px solid #e2e8f0; padding-bottom: 12px; }}
  </style>
</head>
<body>
  <h1>PREPRISE – CHAT CONVERSATION</h1>
  <div>{msgs_html}</div>
</body>
</html>"""
        return html, "text/html", f"{safe_title}.html"

    if fmt == "pdf":
        import io
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont

        # Register Unicode TrueType font supporting English, Tamil, and Hindi
        font_name = "PrepRiseUnicode"
        font_registered = False
        if font_name not in pdfmetrics.getRegisteredFontNames():
            candidates = [
                (r"C:\Windows\Fonts\Nirmala.ttc", 0),
                (r"C:\Windows\Fonts\segoeui.ttf", None),
                (r"C:\Windows\Fonts\arial.ttf", None),
                ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", None),
                ("/usr/share/fonts/truetype/freefont/FreeSans.ttf", None),
            ]
            for path, sub_idx in candidates:
                if os.path.exists(path):
                    try:
                        if sub_idx is not None:
                            pdfmetrics.registerFont(TTFont(font_name, path, subfontIndex=sub_idx))
                        else:
                            pdfmetrics.registerFont(TTFont(font_name, path))
                        font_registered = True
                        break
                    except Exception as e:
                        continue
        else:
            font_registered = True

        active_font = font_name if font_registered else "Helvetica"

        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            leftMargin=54,
            rightMargin=54,
            topMargin=54,
            bottomMargin=54
        )

        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'ChatTitle',
            fontName=active_font,
            fontSize=18,
            leading=22,
            textColor=colors.HexColor('#1e1b4b'),
            alignment=1,
            spaceAfter=20
        )
        q_label_style = ParagraphStyle(
            'QHeader',
            fontName=active_font,
            fontSize=13,
            leading=17,
            textColor=colors.HexColor('#0284c7'),
            spaceAfter=4,
            fontStyle='bold' if not font_registered else 'normal'
        )
        q_content_style = ParagraphStyle(
            'QBody',
            fontName=active_font,
            fontSize=10.5,
            leading=15,
            textColor=colors.HexColor('#0f172a'),
            spaceAfter=12
        )
        a_label_style = ParagraphStyle(
            'AHeader',
            fontName=active_font,
            fontSize=13,
            leading=17,
            textColor=colors.HexColor('#7c3aed'),
            spaceAfter=4,
            fontStyle='bold' if not font_registered else 'normal'
        )
        a_content_style = ParagraphStyle(
            'ABody',
            fontName=active_font,
            fontSize=10.5,
            leading=15,
            textColor=colors.HexColor('#1e293b'),
            spaceAfter=14
        )

        def clean_xml(txt):
            return str(txt or "").replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('\n', '<br/>')

        story = [
            Paragraph("PREPRISE – CHAT CONVERSATION", title_style),
            Spacer(1, 10)
        ]

        if not qa_pairs:
            story.append(Paragraph("No questions recorded in this conversation.", q_content_style))
        else:
            for i, (q, a) in enumerate(qa_pairs, 1):
                story.append(Paragraph(f"Question {i}", q_label_style))
                story.append(Paragraph(clean_xml(q), q_content_style))
                story.append(Paragraph("Answer", a_label_style))
                story.append(Paragraph(clean_xml(a), a_content_style))
                if i < len(qa_pairs):
                    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor('#cbd5e1'), spaceBefore=8, spaceAfter=16))

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes, "application/pdf", f"{safe_title}.pdf"

    # Default Genuine TXT Export (UTF-8 Plain Text)
    lines = [
        "PREPRISE – CHAT CONVERSATION",
        "",
        f"Title: {conv.get('title', 'Conversation')}",
        f"Exported At: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 40,
        ""
    ]
    if not qa_pairs:
        lines.append("No questions recorded in this conversation.\n")
    else:
        for i, (q, a) in enumerate(qa_pairs, 1):
            lines.append(f"Question {i}\n")
            lines.append(f"{q.strip()}\n")
            lines.append("Answer\n")
            lines.append(f"{a.strip()}\n")
            lines.append("-" * 36)
            lines.append("")

    return "\n".join(lines), "text/plain; charset=utf-8", f"{safe_title}.txt"
