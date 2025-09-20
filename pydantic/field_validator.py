from pydantic import BaseModel,EmailStr, field_validator
from typing import List, Dict


class Patients(BaseModel):

  name:str
  age:int
  email:EmailStr
  weight:float
  height:float
  allergies:List[str]
  contact_no:dict[str,str]

  @field_validator('email')
  @classmethod
  def email_validator(cls, value):

    valid_domain_name=['hdfc.com','sbi.com']
    domain_name=value.split('@')[-1]

    if domain_name not in valid_domain_name:
      raise ValueError('Domain name is not valid')
    return value
  
  @field_validator('name')
  @classmethod
  def name_valiadator(cls, value):
    return value.upper()
  
  @field_validator('age', mode='after')
  @classmethod
  def validate_age(cls, value):
    if 0<value<100:
      return value
    else:
      raise ValueError("Age should be in between 0 to 100")



def update_patient_data(patient:Patients):
  
  print(patient.name)
  print(patient.age)
  print(patient.email)


patient_info={'name':'prateek', 'age':'30','email':'xyz@hdfc.com','weight':'63','height':'180','married':False,'allergies':['pollen','dust'],'contact_no':{'Phone':'9838292003'}}

ptn=Patients(**patient_info) #validation , type coercion
update_patient_data(ptn)

"""
Field validator operates in two modes ->
1. Before
2. After
"""





