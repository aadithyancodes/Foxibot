import logging

logger = logging.getLogger(__name__)

import json
import re
from functools import lru_cache

from django.conf import settings
from django.http import JsonResponse, StreamingHttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from groq import Groq

from .models import Lead
from .prompts import FOXIBOT_SYSTEM_PROMPT


@lru_cache(maxsize=1)
def get_groq_client():
    return Groq(
        api_key=settings.GROQ_API_KEY,
        timeout=30.0,
        max_retries=1,
    )


def home(request):
    return render(request, "chatbot/home.html")


def extract_lead_from_reply(reply_text):
    name_match = re.search(
        r"\(\(name:\s*(.*?)\)\)", reply_text, re.IGNORECASE
    )
    phone_match = re.search(
        r"\(\(phone:\s*(.*?)\)\)", reply_text, re.IGNORECASE
    )
    email_match = re.search(
        r"\(\(email:\s*(.*?)\)\)", reply_text, re.IGNORECASE
    )

    if name_match and phone_match and email_match:
        return {
            "name": name_match.group(1).strip(),
            "phone": phone_match.group(1).strip(),
            "email": email_match.group(1).strip(),
        }

    return None


def send_event(event_type, data):
    return (
        f"event: {event_type}\n"
        f"data: {json.dumps(data)}\n\n"
    )


@require_POST
def chat_api(request):
    try:
        if not settings.GROQ_API_KEY:
            return JsonResponse(
                {"error": "Groq API key is missing."},
                status=500,
            )

        data = json.loads(request.body)
        user_message = data.get("message", "").strip()

        if not user_message:
            return JsonResponse(
                {"error": "Message is required."},
                status=400,
            )

        chat_history = request.session.get("chat_history", [])

        chat_history.append({
            "role": "User",
            "text": user_message,
        })

        recent_history = chat_history[-6:]

        messages = [
            {
                "role": "system",
                "content": FOXIBOT_SYSTEM_PROMPT,
            }
        ]

        for item in recent_history:
            role = (
                "assistant"
                if item["role"] == "FoxiBot"
                else "user"
            )

            messages.append({
                "role": role,
                "content": item["text"],
            })

        # Save user message before streaming starts.
        request.session["chat_history"] = chat_history[-12:]

        client = get_groq_client()

        def generate_response():
            full_reply = ""

            try:
                stream = client.chat.completions.create(
                    model=settings.GROQ_MODEL,
                    messages=messages,
                    temperature=0.5,
                    max_completion_tokens=512,
                    stream=True,
                )

                for chunk in stream:
                    if not chunk.choices:
                        continue

                    text = chunk.choices[0].delta.content

                    if text:
                        full_reply += text
                        yield send_event(
                            "message",
                            {"text": text},
                        )

                chat_history.append({
                    "role": "FoxiBot",
                    "text": full_reply,
                })

                request.session["chat_history"] = chat_history[-12:]
                request.session.save()


                
                lead_data = extract_lead_from_reply(full_reply)

                if lead_data:
                    try:
                        Lead.objects.get_or_create(
                        email=lead_data["email"],
                        defaults={
                            "name": lead_data["name"],
                            "phone": lead_data["phone"],
                        },
                    )
                    logger.info("FoxiBot lead saved successfully.")
                    except Exception:
                            logger.exception("FoxiBot lead saving failed")

                yield send_event("done", {"success": True})

            except Exception as error:
    logger.exception("FoxiBot streaming error")

    yield send_event(
        "error",
        {
            "message": "FoxiBot encountered an error. Please try again."
        },
    )

        response = StreamingHttpResponse(
            generate_response(),
            content_type="text/event-stream",
        )

        response["Cache-Control"] = "no-cache, no-transform"
        response["X-Accel-Buffering"] = "no"

        return response

    except Exception:
        return JsonResponse(
            {"error": "Something went wrong. Please try again."},
            status=500,
        )
