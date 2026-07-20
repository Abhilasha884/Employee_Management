from fastapi import Depends,APIRouter,HTTPException
from .database import session
from .model import Employee,Employee_response,standard_response
from .database import engine,get_db
from sqlalchemy.orm import Session
from . import database_model

router=APIRouter()
@router.get('/employee',response_model=standard_response)
def get_employees(db: Session=Depends(get_db)):
    '''to get all employees'''
    db_employees=db.query(database_model.Employee).all()
    return db_employees


@router.get('/employee/search',response_model=standard_response)
def search_employee(Dept:str=None,min_salary:int=None,max_salary:int=None,db:Session=Depends(get_db)):
    '''to search and filter employee based on Department and salary'''
    query = db.query(database_model.Employee)

    if Dept is not None:
        query = query.filter(database_model.Employee.Dept == Dept)

    if min_salary is not None:
        query = query.filter(database_model.Employee.salary >= min_salary)

    if max_salary is not None:
        query = query.filter(database_model.Employee.salary <= max_salary)

    res = query.all()

    return {
        "status": "Success",
        "message": "Employee fetched successfully",
        "data": res
    }



@router.get('/employee/{ID}',response_model=standard_response)
def get_employee(ID:int,db: Session=Depends(get_db)):
    '''to get employee by specific ID'''
    db_employee=db.query(database_model.Employee).filter(database_model.Employee.ID==ID).first()
    if db_employee:
        return {
           "status":"success",
           "message":"Employee fetched successfully",
            "data":db_employee
        }
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


@router.put('/employee/update', response_model=standard_response)
def update_employee(ID: int, e1: Employee, db: Session = Depends(get_db)):
    """Update employee by ID"""
    employee = (db.query(database_model.Employee).filter(database_model.Employee.ID == ID).first())

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.Name = e1.Name
    employee.email = e1.email
    employee.password = e1.password
    employee.Dept = e1.Dept
    employee.salary = e1.salary

    db.commit()
    db.refresh(employee)

    return {
        "status": "success",
        "message": "Employee updated",
        "data": employee
    }



@router.post("/employee/create")
def create_employee(e1: Employee, db: Session = Depends(get_db)):
    """Create new employee"""

    existing_employee = (db.query(database_model.Employee).filter(database_model.Employee.ID == e1.ID).first())

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee already exists"
        )

    new_employee = database_model.Employee(**e1.model_dump())

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "status": "success",
        "message": "Employee created successfully",
        "data": new_employee
    }


@router.delete('/employee/delete')
def delete_employee(ID:int,db:Session=Depends(get_db)):

    '''To delete employee by specifying ID'''
    db_employee = (db.query(database_model.Employee).filter(database_model.Employee.ID == ID).first())

    if not db_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(db_employee)
    db.commit()

    return {
        "status": "success",
        "message": "Employee deleted"
    }
    
