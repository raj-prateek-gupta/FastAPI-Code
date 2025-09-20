from fastapi import FastAPI , Path , HTTPException , Query
import json
from pydantic import BaseModel

app=FastAPI()



#Loading ptaients data
def Load_data():
  with open('patients.json','r') as f:
    data=json.load(f)

  return data

@app.get("/")
def hello():
  return {'message':'Patient Management System API'}


@app.get('/about')
def about():
  return{'name':'Patient Record ' }


@app.get('/view')
def view():
  data=Load_data()
  return data


# Fetching the single patient 

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(...,description="ID of The Patient in the Database",example="P001")):
  data=Load_data()

  if patient_id in data:
    return data[patient_id]
  raise HTTPException(status_code=404, detail="Patient not found")


#Path and Query parameter

@app.get('/sort')

def sort_patients(sort_by: str = Query(...,description="Sort on the basis of height,weight or bmi"), order: str=Query('asc',description="sort in acs or desc")):

  valid_fields=["height","weight","bmi"]

  if sort_by not in valid_fields:
    raise HTTPException(status_code=400,detail=f"Invalid Field selected from {valid_fields}")
  
  if order not in ['asc','desc']:
    raise HTTPException(status_code=400,detail="invalid order is selected between asc or desc ")
  
  data=Load_data()

  sort_order = True if order == 'desc' else False

  sordet_data=sorted(data.values(),key=lambda x:x.get(sort_by),reverse=sort_order)     


  return sordet_data
  

  
