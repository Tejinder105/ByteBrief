"""Configure the model API used by ByteBrief's agents."""

import os
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI

from app.config import DEFAULT_GROQ_MODEL

load_dotenv()

GROQ_BASE_URL = "https://api.groq.com/openai/v1"


def model_provider() -> Literal["Groq", "OpenAI"] | None:
    if os.getenv("GROQ_API_KEY", "").strip():
        return "Groq"
    if os.getenv("OPENAI_API_KEY", "").strip():
        return "OpenAI"
    return None


def model_for(openai_setting: str, openai_default: str) -> str:
    if model_provider() == "Groq":
        return os.getenv("GROQ_MODEL", "").strip() or DEFAULT_GROQ_MODEL
    return os.getenv(openai_setting, "").strip() or openai_default


def create_model_client() -> OpenAI:
    groq_key = os.getenv("GROQ_API_KEY", "").strip()
    if groq_key:
        return OpenAI(api_key=groq_key, base_url=GROQ_BASE_URL, timeout=60.0)
    return OpenAI()
