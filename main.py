import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

class FreelanceLead(BaseModel):
    client_need: str
    estimated_budget_usd: int
    recommended_stack: list[str]

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Extract lead info: we want a mobile app for food delivery in Dhaka, budget around $3000.",
    config={
        "response_mime_type": "application/json",
        "response_schema": FreelanceLead,
    },
)

print(response.text)
