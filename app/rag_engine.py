import json
from pathlib import Path

class RAGEngine:
    def __init__(self):
        kb_path = Path("knowledge_base/autostream_kb.json")
        with open(kb_path, "r", encoding="utf-8") as f:
            self.kb = json.load(f)

    def retrieve(self, query: str) -> str:
        """
        Retrieve relevant information from the knowledge base
        based on the user's query.
        """

        query_lower = query.lower()
        responses = []

        # Pricing & Plans
        if any(word in query_lower for word in ["price", "pricing", "plan", "cost"]):
            for plan in self.kb["plans"]:
                plan_text = (
                    f"{plan['name']} Plan:\n"
                    f"Price: {plan['price']}\n"
                    f"Features: {', '.join(plan['features'])}"
                )
                responses.append(plan_text)

        # Policies
        if any(word in query_lower for word in ["refund", "support", "policy"]):
            policies = self.kb["policies"]
            responses.append(
                f"Refund Policy: {policies['refund']}\n"
                f"Support Policy: {policies['support']}"
            )

        # Fallback
        if not responses:
            responses.append(self.kb["description"])

        return "\n\n".join(responses)
