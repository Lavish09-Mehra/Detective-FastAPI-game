from fastapi import FastAPI
app = FastAPI()

from datetime import date, time
from pydantic import BaseModel, Field
from typing import List, Annotated, Optional
import json

class user_model(BaseModel):

    detective: Annotated[str, Field(..., max_length=20, title='Detective name', description='Enter the name of your detective: ' )]

    experience: Annotated[int, Field(...,ge=0, title='Years of Expreience', description='Enter the number of experience: ', strict=True)]

    specialization: Optional[Annotated[List[str], Field(...,title='Specialization', description='Enter the specialization of your detective: ' )]] = None

    country: Annotated[str, Field(...,title='Country', description='Enter the country name of your detective: ' )]

    id_number : Annotated[int, Field(...,ge=0, title='Years of Expreience', description='Enter the number of experience: ', strict=True)]


class case_model(BaseModel):

    dead_person : Annotated[str, Field(...,title='Deap person name', description='Enter the name of your dead person: ' )]

    title : Annotated[str, Field(..., max_length=20, title='Case title', description='Enter the Case title: ' )]

    description : Annotated[str, Field(..., title='Case description', description='Enter the Case: ' )]

    location : Annotated[str, Field(...,title='Case Location', description='Enter the Case Location where everything happened: ' )]

    CaseDate: date
    CaseTime: time

    suspects : Annotated[List[str], Field(...,title='Suspects', description='Enter the name of suspects: ' )]

    killer : Annotated[str, Field(...,title='Killer name', description='Enter the name of your killer: ' )]

    message : Annotated[str, Field(...,title='Killer message', description='Enter why killer killed the person: ' )]


class suspects_model(BaseModel):

    id : Annotated[int, Field(..., ge=0, title='Suspect id', description='Enter the id of the suspect: ', strict=True)]

    name : Annotated[str, Field(..., max_length=20, title='Suspect name', description='Enter the name of the suspect: ' )]

    case_title : Annotated[str, Field(..., max_length=20, title='Case title', description='Enter the title of the case the suspect belongs to: ' )]

    age : Annotated[int, Field(..., ge=0, title='Suspect age', description='Enter the age of the suspect: ', strict=True)]

    relation : Annotated[str, Field(..., title='Relation', description='Enter the relation of the suspect to the dead person: ' )]

    motive : Annotated[str, Field(..., title='Motive', description='Enter the possible motive of the suspect: ' )]

    is_killer : Annotated[bool, Field(..., title='Is killer', description='Is this suspect the killer?')]


def get_users() -> List:
    try:
        with open('detevtive.json', 'r') as fd:
            data = json.load(fd)
            return data
    except(FileNotFoundError, json.JSONDecodeError): 
        data = []     
        return data

def get_case():
    try:
        with open('case.json', 'r') as fc:
            caseData = json.load(fc)
            return caseData

    except(FileNotFoundError, json.JSONDecodeError):
        caseData = []
        return caseData

def get_suspects() -> List:
    try:
        with open('suspects.json', 'r') as fs:
            suspectData = json.load(fs)
            return suspectData

    except(FileNotFoundError, json.JSONDecodeError):
        suspectData = []
        return suspectData

@app.get('/')
def server_health():
    return 'Server is Up'

@app.post('/create-detective')
def create_detective(user : user_model):
    users = get_users()

    users.append(user.model_dump())
    with open('detevtive.json', 'w') as fw:
        json.dump(users, fw, indent=4)
        return {
            "Detective": user
        }

@app.get('/detectives')
def get_detectives():
    return get_users()


@app.post('/create-case')
def create_cases(case: case_model ):
    cases = get_case()

    cases.append(case.model_dump())
    with open('case.json', 'w') as fcw:
        json.dump(cases, fcw, indent=4)
        return {
            "Case": case
        }

@app.get('/cases')
def get_cases():
    return get_case()

@app.put('/update-detective/{id_number}')
def update_detective(id_number: int, user: user_model):
    users = get_users()

    for i, existing in enumerate(users):
        if existing['id_number'] == id_number:
            users[i] = user.model_dump()
            with open('detevtive.json', 'w') as fw:
                json.dump(users, fw, indent=4)
                return {
                    "Detective": user
                }
    return {"error": f"Detective with id_number {id_number} not found"}

@app.delete('/delete-detective/{id_number}')
def delete_detective(id_number: int):
    users = get_users()

    for i, existing in enumerate(users):
        if existing['id_number'] == id_number:
            deleted = users.pop(i)
            with open('detevtive.json', 'w') as fw:
                json.dump(users, fw, indent=4)
                return {
                    "Deleted": deleted
                }
    return {"error": f"Detective with id_number {id_number} not found"}

@app.put('/update-case/{title}')
def update_case(title: str, case: case_model):
    cases = get_case()

    for i, existing in enumerate(cases):
        if existing['title'] == title:
            cases[i] = case.model_dump()
            with open('case.json', 'w') as fcw:
                json.dump(cases, fcw, indent=4)
                return {
                    "Case": case
                }
    return {"error": f"Case with title {title} not found"}

@app.delete('/delete-case/{title}')
def delete_case(title: str):
    cases = get_case()

    for i, existing in enumerate(cases):
        if existing['title'] == title:
            deleted = cases.pop(i)
            with open('case.json', 'w') as fcw:
                json.dump(cases, fcw, indent=4)
                return {
                    "Deleted": deleted
                }
    return {"error": f"Case with title {title} not found"}


@app.post('/create-suspect')
def create_suspect(suspect: suspects_model):
    suspects = get_suspects()

    suspects.append(suspect.model_dump())
    with open('suspects.json', 'w') as fsw:
        json.dump(suspects, fsw, indent=4)
        return {
            "Suspect": suspect
        }

@app.get('/suspects')
def get_all_suspects():
    return get_suspects()

@app.get('/suspects/{case_title}')
def get_suspects_by_case(case_title: str):
    suspects = get_suspects()

    found = [suspect for suspect in suspects if suspect['case_title'] == case_title]
    if found:
        return found
    return {"error": f"No suspects found for case with title {case_title}"}

@app.put('/update-suspect/{id}')
def update_suspect(id: int, suspect: suspects_model):
    suspects = get_suspects()

    for i, existing in enumerate(suspects):
        if existing['id'] == id:
            suspects[i] = suspect.model_dump()
            with open('suspects.json', 'w') as fsw:
                json.dump(suspects, fsw, indent=4)
                return {
                    "Suspect": suspect
                }
    return {"error": f"Suspect with id {id} not found"}

@app.delete('/delete-suspect/{id}')
def delete_suspect(id: int):
    suspects = get_suspects()

    for i, existing in enumerate(suspects):
        if existing['id'] == id:
            deleted = suspects.pop(i)
            with open('suspects.json', 'w') as fsw:
                json.dump(suspects, fsw, indent=4)
                return {
                    "Deleted": deleted
                }
    return {"error": f"Suspect with id {id} not found"}



