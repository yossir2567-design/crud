from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dal import *
app = FastAPI()


class Student(BaseModel):
    name:str
    age:int
    email:str


@app.get("/students", status_code=200)
def get_students():
    try:
        
        result = read_table()
        return result
    except:
        raise HTTPException(status_code=404, detail="Not found")
        
    

@app.post("/students", status_code=201)
def create_student(student:Student):
    try:
        create__new_student(student.name, student.age, student.email)
    except:
        raise HTTPException(status_code=422, detail="error")
    
    
    