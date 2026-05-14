import json
import re

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from google import genai

from .models import Lead
from .prompts import FOXIBOT_SYSTEM_PROMPT


def home(request):
    return render(request, "chatbot/home.html")


def extract_lead_from_reply(reply_text):
    """
    this function checks whether FoxiBot has returned lead details in this format:
    Example:-
    ((name: Rahul))
    ((phone: 9876543210))
    ((email: rahul@gmail.com))

    If found, we save the lead in database.
    """

    name_match = re.search(r"\(\(name:\s*(.*?)\)\)", reply_text, re.IGNORECASE)
    phone_match = re.search(r"\(\(phone:\s*(.*?)\)\)", reply_text, re.IGNORECASE)
    email_match = re.search(r"\(\(email:\s*(.*?)\)\)", reply_text, re.IGNORECASE)

    if name_match and phone_match and email_match:
        return {
            "name": name_match.group(1).strip(),
            "phone": phone_match.group(1).strip(),
            "email": email_match.group(1).strip(),
        }

    return None


@require_POST
def chat_api(request):
    try:
        if not settings.GEMINI_API_KEY:
            return JsonResponse(
                {"error": "Gemini API key is missing. Please add GEMINI_API_KEY in .env file."},
                status=500,
            )

        data = json.loads(request.body)
        user_message = data.get("message", "").strip()

        if not user_message:
            return JsonResponse({"error": "Message is required."}, status=400)

        chat_history = request.session.get("chat_history", [])

        chat_history.append({
            "role": "User",
            "text": user_message
        })

        recent_history = chat_history[-10:]

        conversation_text = ""
        for item in recent_history:
            conversation_text += f"{item['role']}: {item['text']}\n"

        final_prompt = f"""
{FOXIBOT_SYSTEM_PROMPT}

Conversation so far:
{conversation_text}

Now reply as FoxiBot.
"""

        client = genai.Client(api_key=settings.GEMINI_API_KEY)

        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=final_prompt,
        )

        bot_reply = response.text or "Sorry, I could not generate a response."

        chat_history.append({
            "role": "FoxiBot",
            "text": bot_reply
        })

        request.session["chat_history"] = chat_history[-20:]

        lead_data = extract_lead_from_reply(bot_reply)

        if lead_data:
            Lead.objects.get_or_create(
                email=lead_data["email"],
                defaults={
                    "name": lead_data["name"],
                    "phone": lead_data["phone"],
                }
            )

        return JsonResponse({"reply": bot_reply})

    except Exception as error:
        return JsonResponse(
            {"error": f"Something went wrong: {str(error)}"},
            status=500,
        )