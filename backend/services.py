from models import Job
from sqlalchemy import text
from sqlalchemy.orm import Session
from schemas import JobCreate, JobUpdate

def create_job(db: Session, job_in: JobCreate):
    job_instance = Job(**job_in.model_dump())       # converts our class, JobCreate, into a dictionary or JSON, and then creates a Job object from this information
    db.add(job_instance)                            # adds our newly created Job object into our database
    db.commit()                                     # commits our changes to our database
    db.refresh(job_instance)                        # refreshes our database so that it reflects the changes
    return job_instance

def get_all_jobs(db: Session):
    return db.query(Job).all()

def get_job(db: Session, job_id: int):
    return db.query(Job).filter(Job.id==job_id).first()

def update_job(db: Session, job_id: int, job_update: JobUpdate):
    # 1) fetches the job that we want to update
    job_queryset = db.query(Job).filter(Job.id==job_id).first()

    # 2) if a job with a given id exists,
    if job_queryset:
        # 3) we will convert the pydantic model into a readable dictionary, and exclude all the fields were unset (only include the fields that were provided)
        updates = job_update.model_dump(exclude_unset=True)
        # 4) we will loop through all the key, value pairs that updates.items() gives (.items() just takes the dictionary and produces all the key and value pairs of it)
        for key, value in updates.items():
            setattr(job_queryset, key, value)           # equivalent to job_queryset.key = value
        db.commit()
        db.refresh(job_queryset)
    return job_queryset

def delete_job(db: Session, job_id: int):
    job_queryset = db.query(Job).filter(Job.id==job_id).first()
    if job_queryset:
        db.delete(job_queryset)
        db.commit()
    return job_queryset