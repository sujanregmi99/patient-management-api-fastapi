from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel,Field,computed_field
import json
from typing import Annotated,Literal,Optional


def load_data():
    with open('patient.json','r') as f:
        data = json.load(f)
        return data


def save_data(data):
    with open("patient.json", "w") as f:
        json.dump(data, f, indent=4)


class PatientUpdate(BaseModel):
    
    name: Annotated[Optional[str],Field(default=None,description='Name of Patient')]
    age : Annotated[Optional[int],Field(default=None,gt=0,lt=120,description='Age of Patient')]
    gender: Annotated[Literal['Male','Female','Other'],Field(default=None,description='Gender of Patient')]
    city: Annotated[Optional[str],Field(default=None,description='City of Patient')]
    contact: Annotated[Optional[str],Field(default=None,description='Contact number of patient')]
    email:  Annotated[Optional[str],Field(default=None,description='Email address of patient')]
    height: Annotated[Optional[float],Field(default=None,description='Height of patient')]
    weight: Annotated[Optional[float],Field(default=None,description='Weight of patient')]

        
class Patient(BaseModel):
    id: Annotated[int,Field(...,description='id of patient')]
    name: Annotated[str,Field(...,description='Name of Patient')]
    age : Annotated[int,Field(...,gt=0,lt=120,description='Age of Patient')]
    gender: Annotated[Literal['Male','Female','Other'],Field(...,description='Gender of Patient')]
    city: Annotated[str,Field(...,description='City of Patient')]
    contact: Annotated[str,Field(...,description='Contact number of patient')]
    email:  Annotated[str,Field(...,description='Email address of patient')]
    height: Annotated[float,Field(...,description='Height of patient')]
    weight: Annotated[float,Field(...,description='Weight of patient')]
    
    @computed_field
    @property
    def bmi_calc(self)-> float:
        bmi = round(self.weight/self.height**2,2)
        return bmi


app = FastAPI()
@app.get('/')
def main():
    return 'Patient Management System'

@app.get('/data')
def get_data():
    data = load_data()
    return data

@app.get('/patient/{id}')
def get_id(id: int):
    data =load_data()
    for patient in data:
        if patient.get("id")== id:
            return patient
        
        
    raise HTTPException(status_code=404,detail='Patient not found')

@app.post('/create',status_code=status.HTTP_201_CREATED)
def create_data(patient:Patient):
    data = load_data()
    
    for existing_data in data:
        if existing_data["id"] == patient.id:
            raise HTTPException(status_code=409,detail='Patient already present for the id')
        
    patient_dict = patient.model_dump()
    data.append(patient_dict)
    save_data(data)
    return{
        "message":"Patient created and added to db.",
        "patient" : patient_dict
    }


@app.put('/update/{id}',status_code=status.HTTP_200_OK)
def update_data(id:int, patient:PatientUpdate):
    data = load_data()
    for existing_data in data:
        if existing_data["id"]==id:
            
            data_dict = patient.model_dump(exclude_unset=True)
            existing_data.update(data_dict)
            if "height" in data_dict or "weight" in data_dict:
                    existing_data["bmi_calc"] = round(existing_data["weight"] /existing_data["height"] ** 2,2)
            save_data(data)
            return{
                "message":"Patient Data Updated Successfully"
            }
    
    raise HTTPException(
        status_code=403,
        detail='Data does not exist'
    )
        
        




@app.delete('/delete/{id}',status_code=status.HTTP_200_OK)
def delete_data(id:int):
    data = load_data()
    for patient in data[:]:
        if patient["id"] == id:
            data.remove(patient)
            save_data(data)
            return {
                "message":"Data Deleted Successfully"
            }
    raise HTTPException(
        status_code=404,
        detail='Data does not exist'
    )