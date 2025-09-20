from pydantic import BaseModel, AnyUrl, EmailStr
from typing import List, Dict

class Address(BaseModel):

  city:str
  state:str
  pin:str

class Patient(BaseModel):

  name:str
  age:int
  address:Address
  gender:str


def update_patient_data(patient:Patient):

  print(patient.name)
  print(patient.age)
  print(patient.address)
  print(patient.gender)
  

address_dict={'city':'Ballia','state':'Uttar Pradesh','pin':'277001'}
address1=Address(**address_dict)  

patient_info={'name':'prateek', 'age':'84', 'address':address1, 'gender':'male'}

ptn = Patient(**patient_info)

# SERIALIZATION

info=ptn.model_dump()
print(info)
print(type(info))

info2=ptn.model_dump_json()
print(info2)
print(type(info2))