from sqlalchemy import Column, Integer, String, Text
from database import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String)
    phone = Column(String)
    status = Column(String)
    notes = Column(Text)