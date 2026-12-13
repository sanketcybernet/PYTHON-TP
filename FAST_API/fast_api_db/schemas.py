
from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    std: int
    marks: float


class StudentResponse(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float

    class Config:
        from_attributes = True
