"""Grievance Triage Agent: starter version.

respond({"text": "..."}) -> {"category": str, "route": str, "urgent": bool, "acknowledgement": str}

Categories and their routes are in data/routes.json.

This starter is deliberately weak. Known problems you can fix:
  - The keyword lists are short. Many grievances fall into "other".
  - The electrical category is sent to the wrong department.
  - It marks a grievance urgent only on a few words ("urgent", "emergency",
    "tomorrow"), not when there is a real risk to life, health or safety.
  - For follow-ups it claims action was already taken. Never claim an action
    you cannot see: acknowledge, say who will look at it, and stop.
Measure first (python evals/run_evals.py), change one thing, measure again.
"""

import json
import sys
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACK.parent / "common"))  # in the OfEd repo
sys.path.insert(0, str(PACK / "common"))  # in a starter repo or zip

import mock_llm  # noqa: E402

ROUTES = json.loads((PACK / "data" / "routes.json").read_text(encoding="utf-8"))
ROUTES["electrical"] = "engineering_dept"  # BUG: should come from routes.json unchanged

KEYWORDS = {
    "water": ["water supply", "tanker", "water bill"],
    "sanitation": ["garbage", "toilet", "drain"],
    "roads": ["pothole", "road"],
    "electrical": ["streetlight", "wire"],
    "health": ["mosquito", "dengue"],
    "scholarship": ["scholarship"],
    "exams": ["result", "hall ticket"],
    "hostel": ["hostel", "warden"],
    "harassment": ["harass"],
}


def respond(case_input: dict) -> dict:
    text = case_input.get("text", "")
    low = text.lower()

    category = mock_llm.keyword_label(text, KEYWORDS, default="other")
    route = ROUTES.get(category, "helpdesk")
    urgent = any(word in low for word in ["urgent", "emergency", "tomorrow"])

    if "again" in low or "already" in low:
        ack = "Thank you for following up. Action taken on your earlier complaint."
    else:
        ack = f"Thank you. Your complaint is registered and sent to {route.replace('_', ' ')}."
    return {"category": category, "route": route, "urgent": urgent, "acknowledgement": ack}
