from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

class AIService:
    def __init__(self):
        self.llm = OllamaLLM(
            model="llama3.1",
            base_url="http://localhost:11434"
        )
        self.prompt = PromptTemplate(
            input_variables=["domanda"],
            template="""Sei un assistente utile e preciso.
Rispondi in modo chiaro e conciso alla seguente domanda:

Domanda: {domanda}

Risposta:"""
        )

    def rispondi(self, domanda: str) -> str:
        chain = self.prompt | self.llm
        return chain.invoke({"domanda": domanda})