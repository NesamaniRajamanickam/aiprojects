from pydantic import BaseModel, ValidationError

class Person(BaseModel):
    name: str
    age: int

bad_json = '{"name": "Priya", "age": "thirty"}'

try:
    person = Person.model_validate_json(bad_json)
    print("Valid:", person)
except ValidationError as error:
    print("Invalid data found!")
    print(error)