class ConversationState:
    def __init__(self):
        self.intent = None
        self.in_lead_flow = False

        self.name = None
        self.email = None
        self.platform = None

        self.history = []

        # LangGraph I/O
        self.user_input = None
        self.response = None

    def is_lead_complete(self) -> bool:
        return all([self.name, self.email, self.platform])
