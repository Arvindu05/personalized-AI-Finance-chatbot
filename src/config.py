import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    IBM_GRANITE_API_KEY = os.getenv("IBM_GRANITE_API_KEY")
    # For Hugging Face, you might directly use models or need a token for some APIs
    HUGGING_FACE_API_KEY = os.getenv("HUGGING_FACE_API_KEY")
    HUGGING_FACE_MODEL_NAME = "distilbert/distilgpt2" # A smaller, faster model for demonstration
    # You might also use a more powerful model like "mistralai/Mistral-7B-Instruct-v0.2" if you have the resources.

    # Financial topics
    FINANCIAL_TOPICS = ["savings", "taxes", "investments", "budgeting", "spending patterns"]

    # Demographic thresholds for personalization
    STUDENT_KEYWORDS = ["student", "university", "college", "school"]
    PROFESSIONAL_KEYWORDS = ["professional", "career", "job", "work"]