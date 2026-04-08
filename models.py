from pydantic import BaseModel

class Observation(BaseModel):
    input: str

class Action(BaseModel):
    output: str
