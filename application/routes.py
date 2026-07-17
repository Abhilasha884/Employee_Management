from fastapi import APIRouter,HTTPException
from .database import employee
from .model import Employee,Employee_response,standard_response


router=APIRouter()
@router.get('/employee')
def get_employees():
    '''to get all employees'''
    return employee


@router.get('/employee/search',response_model=standard_response)
def search_employee(Dept:str=None,min_salary:int=None,max_salary:int=None):
    '''to search and filter employee based on Department and salary'''
    res=[]
    for i in employee:
        if Dept is not None and i['Dept']!=Dept:
            continue
        if min_salary is not None and i['salary']<min_salary:
            continue
        if max_salary is not None and i['salary']>max_salary:
            continue
        res.append(i)
    return{
        "status":"Success",
        "message":"Employee fetched successfully",
        "data":res
    }




@router.get('/employee/{ID}',response_model=standard_response)
def get_employee(ID:int):
    '''to get employee by specific ID'''
    for i in employee:
        if i['ID']==ID:
            return {
                "status":"success",
                "message":"Employee fetched successfully",
                "data":i
            }
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )




@router.put('/employee/update',response_model=standard_response)
def update_employee(ID:int,e1:Employee):
    '''to modify employee by specifying ID'''
    for index,e in enumerate(employee):
        if e['ID']==ID:
            employee[index]=e1.model_dump()
            return{
                "status":"success",
                "message":"Employee updated",
                "data":e1
            }
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@router.post('/employee/create')
def create_employee(e1:Employee):
        '''To create new entry of employee'''
        for i in employee:
            if i["ID"]==e1.ID:
                raise HTTPException(
                    status_code=400,
                    detail="Employee already exist"
                )
        employee.append(e1.model_dump())
        return{
            "status":"success",
            "message":"Employee created successfully"
        }

@router.delete('/employee/delete')
def delete_employee(ID:int):
    '''To delete employee by specifying ID'''
    for index,e in enumerate(employee):
        if e['ID']==ID:
            employee.pop(index)
            return{
                "status":"success",
                "message":"Employee deleted"
            }
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
    
