
import os
import secrets

from flask import (
    Blueprint,
    request,
    session,
    jsonify,
    render_template
)

from cropvision_chatbot import (
    chatbot_response,
    create_chat_history,
    get_chatbot_welcome
)


chatbot_bp = Blueprint("cropvision_chatbot", __name__)

MAX_HISTORY_MESSAGES = 16
MAX_MESSAGE_LENGTH = 4000


def get_history():
    history = session.get("cropvision_chat_history")

    if not isinstance(history, list) or not history:
        history = create_chat_history()

    if not history or history[0].get("role") != "system":
        history = create_chat_history()

    return history


def save_history(history):
    system_message = history[0]

    conversation = history[1:][-MAX_HISTORY_MESSAGES:]

    session["cropvision_chat_history"] = [
        system_message,
        *conversation
    ]

    session.modified = True


@chatbot_bp.route("/chatbot", methods=["GET", "POST"])
def chatbot_page():

    language = session.get("cropvision_language", "en")

    if request.method == "POST":

        action = request.form.get("action", "send")

        if action == "clear":
            save_history(create_chat_history())

        elif action == "language":
            language = request.form.get("language", "en")

            if language not in ("en", "gu"):
                language = "en"

            session["cropvision_language"] = language

    history = get_history()

    return render_template(
        "chatbot.html",
        history=history,
        question="",
        answer="",
        language=language,
        welcome=get_chatbot_welcome(language)
    )


@chatbot_bp.route("/api/chatbot", methods=["POST"])
def chatbot_api():

    data = request.get_json(silent=True) or {}

    message = str(data.get("message", "")).strip()
    language = data.get("language", "auto")

    if not message:
        return jsonify({
            "success": False,
            "error": "Please enter a message."
        }), 400

    if len(message) > MAX_MESSAGE_LENGTH:
        return jsonify({
            "success": False,
            "error": "Message is too long."
        }), 400

    if language not in ("en", "gu", "auto"):
        language = "auto"

    history = get_history()

    try:
        answer = chatbot_response(
            message=message,
            language=language,
            history=history
        )

        if not answer:
            raise ValueError("The chatbot returned an empty response.")

        # Important: save both messages in conversation history.
        history.append({
            "role": "user",
            "content": message
        })

        history.append({
            "role": "assistant",
            "content": answer
        })

        save_history(history)

        return jsonify({
            "success": True,
            "answer": answer
        })

    except Exception as error:
        print("CropVision chatbot error:", error)

        return jsonify({
            "success": False,
            "error": "The AI assistant is temporarily unavailable. Please try again."
        }), 500


@chatbot_bp.route("/api/chatbot/clear", methods=["POST"])
def clear_chatbot_api():

    save_history(create_chat_history())

    return jsonify({
        "success": True,
        "message": "Conversation cleared."
    })


def register_chatbot_route(app):

    if not app.secret_key:
        app.secret_key = (
            os.getenv("FLASK_SECRET_KEY")
            or secrets.token_hex(32)
        )

    if "cropvision_chatbot" not in app.blueprints:
        app.register_blueprint(chatbot_bp)
