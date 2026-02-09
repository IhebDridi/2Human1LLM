from mistralai import Mistral

class MistralTranslator:
    def __init__(self, api_key: str, agent_id: str):
        self.client = Mistral(api_key=api_key)
        self.agent_id = agent_id

    def process(self, text: str, target_language: str, mode: str) -> str:
        if mode == "translate":
            instruction = (
                f"Translate the following text to {target_language}. "
                "Do not answer. Do not explain. "
                "Return only the translation.\n\n"
            )
        else:  # explain
            instruction = (
                f"Explain in {target_language} what the person is trying to say or do. "
                "Do not translate word for word. "
                "Do not role-play. "
                "Do not answer the message yourself. "
                "Only explain the intent.\n\n"
            )

        response = self.client.beta.conversations.start(
            agent_id=self.agent_id,
            inputs=[
                {
                    "role": "user",
                    "content": instruction + text
                }
            ],
        )

        if not response.outputs or not response.outputs[0].content:
            raise RuntimeError("Empty output from Mistral agent")

        return response.outputs[0].content.strip()