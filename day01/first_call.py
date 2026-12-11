from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL = "gemini-3.5-flash-lite"   # e.g. from list_models.py, without the "models/" prefix

response = client.models.generate_content(
    model=MODEL,
    contents="My Kubernetes pod is in CrashLoopBackOff. What should I check first?",
    config=types.GenerateContentConfig(
        system_instruction="You are a senior DevOps engineer. Answer in 3 short bullet points.",
        temperature=0.2,
        max_output_tokens=300,
    ),
)

print(response.text)
print("---")
print("finish_reason :", response.candidates[0].finish_reason)
print("input tokens  :", response.usage_metadata.prompt_token_count)
print("output tokens :", response.usage_metadata.candidates_token_count)