from google import genai
from app.config import GOOGLE_API_KEY

class IntentClassifier:
    def __init__(self):
        # Initialize Gemini client
        self.client = genai.Client(api_key=GOOGLE_API_KEY)

    def classify(self, user_input: str) -> str:
        prompt = f"""
You are an intent classification system.

Classify the user's message into exactly ONE of the following labels:
- greeting
- product_query
- high_intent_lead

Definitions:
- greeting: casual greeting or small talk
- product_query: asking about features, pricing, plans, or policies
- high_intent_lead: intent to sign up, buy, try, or start using the product

Respond with ONLY the label. No explanation.

User message:
{user_input}
"""

        response = self.client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        intent = response.text.strip().lower()

        if intent not in {"greeting", "product_query", "high_intent_lead"}:
            return "product_query"

        return intent
