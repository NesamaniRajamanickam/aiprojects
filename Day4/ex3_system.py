from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()                       # reads your key from .env

class Product(BaseModel):            # the shape you want back
    name: str
    price: int

client = genai.Client()
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(
        timeout=60_000,  # 60 seconds, in milliseconds
        retry_options=types.HttpRetryOptions(attempts=5),
    )
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",       # use the model from your Day 1 script
    contents="The pen costs 20 rupees",
    config={
        "system_instruction": "Write all names in capital letters.",   # new line
        "response_mime_type": "application/json",
        "response_json_schema": Product.model_json_schema(),
    },
)

product = Product.model_validate_json(response.text)
print(product)