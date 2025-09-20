"""
computed fields are used to compute the values of any field using the values of the field provided by the user

like bmi calculation by the values of hieght and weight 
"""

from pydantic import BaseModel, EmailStr, AnyUrl, computed_field
from typing import List, Dict

class Patient(BaseModel):

  name:str
  age:int
  Email:EmailStr
  weight:float
  height:float
  allergies:List[str]
  contact:dict[str,str]

  @computed_field
  @property
  def bmi_calculation(self) -> float:
    bmi=round(self.weight/(self.height**2),2)
    return bmi


def update_patient_data(patient:Patient):

  print(patient.name)
  print(patient.age)
  print(patient.Email)
  print(patient.weight)
  print(patient.height)
  print(patient.bmi_calculation)
  print(patient.allergies)
  print(patient.contact)

patient_info={'name':'prateek', 'age':'84','Email':'xyz@hdfc.com','weight':'63','height':'1.78','allergies':['pollen','dust'],'contact':{'Phone':'9838292003'}}

ptn = Patient(**patient_info)

update_patient_data(ptn)



