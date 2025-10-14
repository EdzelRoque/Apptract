from fastapi import FastAPI, Depends, HTTPException                      # provides all the functionality to create an API
import services, models, schemas
from database import get_db, engine
from sqlalchemy.orm import Session

from fastapi.middleware.cors import CORSMiddleware              # ensures our React frontend can successfully make fetch requests to this API

app = FastAPI()                                                 # creates application instance, where we will register routes to

@app.get("/")
def default():
    return {"message": "Hello World"}

@app.get("/jobs/", response_model=list[schemas.Job])
async def get_all_jobs(db: Session=Depends(get_db)):
    return services.get_all_jobs(db)

@app.get("/jobs/{job_id}", response_model=schemas.Job)
async def get_job_by_id(job_id: int, db: Session=Depends(get_db)):
    job_queryset = services.get_job(db, job_id)
    if job_queryset:
        return job_queryset
    raise HTTPException(status_code=404, detail='Job not found')

@app.post("/jobs/", response_model=schemas.Job)
async def create_job(job: schemas.JobCreate, db: Session=Depends(get_db)):
    return services.create_job(db, job)

@app.put("/jobs/{job_id}", response_model=schemas.Job)
async def update_job(job_id: int, job: schemas.JobUpdate, db: Session=Depends(get_db)):
    job_queryset = services.update_job(db, job_id, job)
    if job_queryset:
        return job_queryset
    raise HTTPException(status_code=404, detail='Job not found')

@app.delete("/jobs/{job_id}", response_model=schemas.Job)
async def delete_job(job_id: int, db: Session=Depends(get_db)):
    job_queryset = services.delete_job(db, job_id)
    if job_queryset:
        return job_queryset
    raise HTTPException(status_code=404, detail='Job not found')

# origins = [
#     "http://localhost:3000"
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# memory_db = {"entries": []} # simply creates an in memory database using a dictionary

# all_entries = [
#     Entry(entry_id=1, entry_company='Amazon', entry_position='SWE Intern', entry_description='Bachelors Degree required'),
#     Entry(entry_id=2, entry_company='Apple', entry_position='Data Scientist', entry_description='PHP Development'),
#     Entry(entry_id=3, entry_company='Google', entry_position='AI Engineer', entry_description='Java Proficient'),
#     Entry(entry_id=4, entry_company='Uber', entry_position='Frontend Developer', entry_description='Product Managment skills'),
#     Entry(entry_id=5, entry_company='Meta', entry_position='DevOps', entry_description='Team Leader'),
# ]


# Decorators -- use 'app' object that we created for the root of our decorators
# GET, POST, PUT, DELETE

# @app.get("/")
# def default():
#     return {"message": "Hello World"}

# @app.get("/entries", response_model=List[Entry])
# def get_entries():
#     return all_entries

# @app.get("/entries/{entries_id}", response_model=Entry)
# def get_entry(entries_id : int):
#     for entry in all_entries:
#         if entry.entry_id == entries_id:
#             return entry

# @app.post('/entries', response_model=Entry)
# def create_entry(entry: EntryCreate):

#     new_entry = Entry(entry_id=max(entry.entry_id for entry in all_entries) + 1, 
#                       entry_company=entry.entry_company, entry_position=entry.entry_position, 
#                       entry_description=entry.entry_description)

#     all_entries.append(new_entry)

#     return new_entry

# @app.put('/entries/{entry_id}', response_model=Entry)
# def update_entry(entry_id: int, updated_entry: EntryUpdate):
#     for entry in all_entries:
#         if entry.entry_id == entry_id:
#             if updated_entry.entry_company is not None:
#                 entry.entry_company = updated_entry.entry_company
#             if updated_entry.entry_position is not None:
#                 entry.entry_position = updated_entry.entry_position
#             if updated_entry.entry_description is not None:
#                 entry.entry_description = updated_entry.entry_description
#             return entry
#     raise HTTPException(status_code=404, detail='Entry not found')

# @app.delete('/entries/{entry_id}')
# def delete_entry(entry_id: int):
#     for index, entry in enumerate(all_entries):
#         if entry.entry_id == entry_id:
#             deleted_entry = all_entries.pop(index)
#             return deleted_entry
#     raise HTTPException(status_code=404, detail='Entry not found')