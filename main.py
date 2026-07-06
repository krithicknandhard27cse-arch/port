from fastapi import FastAPI
from database import engine, SessionLocal
from models import Base, Lead
from schemas import LeadCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Clinic CRM Running"}


@app.post("/leads")
def create_lead(lead: LeadCreate):
    db = SessionLocal()

    new_lead = Lead(
        patient_name=lead.patient_name,
        phone=lead.phone,
        status=lead.status,
        notes=lead.notes
    )

    db.add(new_lead)
    db.commit()

    return {"message": "Lead Created"}


@app.get("/leads")
def get_leads():
    db = SessionLocal()

    leads = db.query(Lead).all()

    return leads


@app.put("/leads/{lead_id}")
def update_lead(lead_id: int, lead: LeadCreate):
    db = SessionLocal()

    existing_lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not existing_lead:
        return {"message": "Lead not found"}

    existing_lead.patient_name = lead.patient_name
    existing_lead.phone = lead.phone
    existing_lead.status = lead.status
    existing_lead.notes = lead.notes

    db.commit()

    return {"message": "Lead Updated"}


@app.delete("/leads/{lead_id}")
def delete_lead(lead_id: int):
    db = SessionLocal()

    lead = db.query(Lead).filter(Lead.id == lead_id).first()

    if not lead:
        return {"message": "Lead not found"}

    db.delete(lead)
    db.commit()

    return {"message": "Lead Deleted"}