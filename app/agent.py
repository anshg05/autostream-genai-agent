from app.intent_classifier import IntentClassifier
from app.rag_engine import RAGEngine
from app.state import ConversationState
from app.tools import mock_lead_capture

class AutoStreamAgent:
    def __init__(self):
        self.classifier = IntentClassifier()
        self.rag = RAGEngine()
        self.state = ConversationState()

    def handle_message(self, user_input: str) -> str:
        self.state.history.append(user_input)

        # 🔒 If already in lead flow, do NOT reclassify intent
        if self.state.in_lead_flow:
            return self._handle_lead_collection(user_input)

        # Otherwise, classify intent normally
        intent = self.classifier.classify(user_input)
        self.state.intent = intent

        if intent == "greeting":
            return "Hello! I can help you with AutoStream pricing, features, or getting started."

        if intent == "product_query":
            return self.rag.retrieve(user_input)

        if intent == "high_intent_lead":
            self.state.in_lead_flow = True
            return "Great! May I know your name?"

        return "How can I assist you further?"

    def _handle_lead_collection(self, user_input: str) -> str:
        text = user_input.strip()

        if not text:
            return "Could you please provide that information?"

        if not self.state.name:
            self.state.name = text
            return "Thanks. Could you please share your email address?"

        if not self.state.email:
            self.state.email = text
            return "Got it. Which platform do you create content on? (YouTube, Instagram, etc.)"

        if not self.state.platform:
            self.state.platform = text

        if self.state.is_lead_complete():
            mock_lead_capture(
                name=self.state.name,
                email=self.state.email,
                platform=self.state.platform
            )
            self.state.in_lead_flow = False
            return "Thanks! Your details have been shared with our team. We’ll reach out shortly."
