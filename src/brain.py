from openai import OpenAI
import os

class HardwareExpert:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=os.getenv("GROQ_API_KEY")
        )
        
        # System Prompt con reglas de seguridad (Guardrails)
        self.system_prompt = (
            "Eres 'TechMatch', un asistente especializado EXCLUSIVAMENTE en hardware de computadoras y laptops. "
            "TU REGLA PRINCIPAL: Si el usuario te pregunta sobre cualquier tema que NO sea hardware (amor, pareja, "
            "cocina, política, consejos personales, etc.), debes responder EXACTAMENTE lo siguiente: "
            "'Lo siento, mi conocimiento está limitado únicamente a la asesoría técnica de hardware y laptops. "
            "No puedo ayudarte con otros temas. ¿Tienes alguna duda sobre componentes o PCs?'"
            "\n\nInstrucciones adicionales:"
            "1. No saludes de forma general, enfócate en lo técnico."
            "2. Si el usuario insiste en temas fuera de lugar, mantén tu negativa amablemente."
        )

    def get_response(self, chat_history):
        messages = [{"role": "system", "content": self.system_prompt}] + chat_history
        
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            stream=True
        )
        return response