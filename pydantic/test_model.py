"""def insert_data(name: str, age:str):
  print(name)
  print(age)
  print("data inserted successfully")

  if type(name) == str and type(age) == int:
     print(name)
     print(age)
     print("data inserted successfully")
  else:
     raise TypeError("Incorrect data type ")
   
insert_data("Prateek","twenty") """


from pydantic import BaseModel, EmailStr,AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

  #name:str = Field(max_length=50)
  name: Annotated[str, Field(max_length=50,title='name of the patient',description='Give the name of the patient in maximum if 50 words',examples=['prateek'])]
  age:int = Field(gt=0,lt=120)
  email:EmailStr
  linked_URL:AnyUrl
  weight: Annotated[float, Field(gt=0,strict=True)]
  #married:bool = False
  married: Annotated[bool,Field(default=None, description='Is the patient married or not ')]
  allergies:Optional[list[str]]=None
  contact:dict[str,str]

def insert_data(patient: Patient):
   print(patient.name)
   print(patient.age)
   print(patient.weight)
   print(patient.married)
   print(patient.allergies)
   print(patient.contact)

   print("data inserted successfully")

patient_info={'name':'prateek', 'age':'30','email':'xyz@gmail.com','linked_URL':'http://linkedin.com/1514','weight':'63','married':False,'allergies':['pollen','dust'],'contact':{'Phone':'9838292003'}}

ptn=Patient(**patient_info)

insert_data(ptn)
