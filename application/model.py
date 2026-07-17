from pydantic import BaseModel,EmailStr

class Employee(BaseModel):
    '''Basic model to create employee'''
    ID:int
    Name:str
    email:EmailStr
    password:str
    Dept:str
    salary:int


class Employee_response(BaseModel):
    '''model for displaying only validated fields'''
    ID:int
    Name:str
    Dept:str
    salary:int

class standard_response(BaseModel):
    '''standard response for api request'''
    status:str
    message:str
    data:Employee_response  | list[Employee_response] | None