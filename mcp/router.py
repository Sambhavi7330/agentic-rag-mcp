class MessageRouter:
    def __init__(self):
        self.agents = {}

    def register(self, name, agent):
        self.agents[name] = agent

    def send(self, message):
        print(f"[MCP] {message.sender} ➝ {message.receiver} | {message.type} | Trace: {message.trace_id}")
        return self.agents[message.receiver].handle(message, self)  