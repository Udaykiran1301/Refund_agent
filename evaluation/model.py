
import os
from dotenv import load_dotenv
from deepeval.models import LiteLLMModel

load_dotenv()

eval_model = LiteLLMModel(
    model="groq/openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)
