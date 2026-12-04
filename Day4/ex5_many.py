from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from google.genai import types

load_dotenv()

class Product(BaseModel):
    name: str
    price: int

#client = genai.Client()          # this line was missing
client = genai.Client(
    http_options=types.HttpOptions(
        timeout=60_000,  # 60 seconds, in milliseconds
        retry_options=types.HttpRetryOptions(attempts=5),
    )
)
sentences = [
    "The pen costs 20 rupees.",
    "A notebook is 50 rupees.",
    "This bag costs 450 rupees.",
]

for sentence in sentences:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=sentence,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Product.model_json_schema(),
        },
    )
    product = Product.model_validate_json(response.text)
    print(product)