from pydantic import BaseModel

class LeadCreate(BaseModel):
    patient_name: str
    phone: str
    status: str
    notes: str