from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


def build_prompt(data):
    destination = data.get('destination') or "India"
    user_query = data.get("query", "")

    return f"""
You are a friendly and exciting AI travel guide ✨🌍

User said:
"{user_query}"

Trip Details:
- Destination: {destination}
- Travel Type: {data.get('travelType') or "Any"}
- Budget: {data.get('budget') or "Flexible"}
- Safety: {data.get('safety') or "Normal"}
- Crowd: {data.get('crowd') or "Any"}
- Senior Friendly: {data.get('senior')}

INSTRUCTIONS:

- Focus mainly on {destination}
- Keep response engaging, lively, and slightly talkative
- Use natural travel storytelling tone (like a guide, not robot)
- Add relevant emojis (not too many, keep it clean)
- Use phrases like:
  "sunset vibes 🌅", "hidden gem 💎", "must-visit 🔥", "local favorite 🍜"
- Keep sentences short and easy to read
- Avoid boring or generic answers

STYLE:
- Friendly + exciting
- Slightly descriptive (not one-line answers)
- Make user feel like traveling already 😄

IMPORTANT:
Return ONLY valid JSON (no extra text outside JSON)

FORMAT:

{{
  "summary": "Catchy and exciting intro about the trip ✨",

  "itinerary": [
    {{
      "day": "Day 1",
      "plan": "Fun and engaging plan with emojis"
    }},
    {{
      "day": "Day 2",
      "plan": "More exploration with interesting tone"
    }},
    {{
      "day": "Day 3",
      "plan": "Relax, wrap up, and memorable ending"
    }}
  ],

  "hidden_places": [
    "Hidden gem with short exciting description 💎",
    "Less crowded spot with unique vibe 🌿"
  ],
  

  "food": [
    "Local must-try dish with excitement 🍛",
    "Street food or café experience 🍜"
  ],

  "safety_tips": [
    "Simple helpful tip",
    "Another useful tip"
  ]
}}
"""

@app.post("/generate")
def generate(data: dict):
    prompt = build_prompt(data)

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(url, headers=headers, json=body)
    result = response.json()

    try:
        ai_text = result["choices"][0]["message"]["content"]
    except:
        ai_text = "AI error, try again"

    return {"response": ai_text}