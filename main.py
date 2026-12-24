import os

from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()


classifier = pipeline(task="text-generation")
classifier(inputs="my name is Phuong. what is your name?")
