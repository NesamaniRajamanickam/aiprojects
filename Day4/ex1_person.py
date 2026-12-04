from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()                       # reads your key from .env

class Person(BaseModel):            # the shape you want back
    name: str
    age: int

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",       # use the model from your Day 1 script
    contents="My name is Priya, I am 30.",
    config={
        "response_mime_type": "application/json",
        "response_json_schema": Person.model_json_schema(),
    },
)

person = Person.model_validate_json(response.text)
print(person)