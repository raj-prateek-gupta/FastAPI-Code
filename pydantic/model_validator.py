"""
Model validators are used to validating the multiple fields after combining them .
"""


from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):

  name:str
  age:int 
  weight:float
  email:EmailStr
  allergies:List[str]
  contact:dict[str,str]

  @model_validator(mode='after')
  def validate_emergency_contact(cls, model):
    if model.age > 60 and 'emergency' not in model.contact:
      raise ValueError('Patient age greater than 60 should have emergency contact')
    return model


def update_patient_data(patient:Patient):
  
  print(patient.name)
  print(patient.age)
  print(patient.email)


patient_info={'name':'prateek', 'age':'84','email':'xyz@hdfc.com','weight':'63','allergies':['pollen','dust'],'contact':{'Phone':'9838292003','emergency':'785562'}}

ptn = Patient(**patient_info)

update_patient_data(ptn)