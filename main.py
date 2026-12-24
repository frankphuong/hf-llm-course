import os

from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()


gen = pipeline(task="text-generation", model="HuggingFaceTB/SmolLM2-360M")
print(gen(inputs="what is Hugging Face?", max_new_token=1024))
