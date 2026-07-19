from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Student(BaseModel):
    name: str = Field(default="Ansh Rohilla", description="The name of the student")
    age: Optional[int] = Field(default=None, description="The age of the student")
    email: EmailStr = Field(default="ansh.rohilla@example.com", description="The email of the student")
    cgpa: float = Field(default=6.0, gt=0.0, lt=10.0, description="The CGPA of the student")

new_student = Student(name="John Doe", age=25, email="john.doe@example.com", cgpa=1.1)

student = Student(**new_student.model_dump())

print(student)