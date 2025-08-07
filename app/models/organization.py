from pydantic import BaseModel
from sqlalchemy import Column , String , ForeignKey, Integer
from app.db.session import Base
from sqlalchemy.orm import relationship

class Organization(Base):

    __tablename__ = 'organizations'
    id = Column(Integer , primary_key=True, index=True)
    name = Column(String , nullable=False)
    building_id = Column(Integer , ForeignKey("buildings.id"))

    phones = relationship("Phone" , back_populates="organization")
    building = relationship("Building", back_populates="organizations")

    activities = relationship("Activity" ,secondary="organization_activities",  back_populates='organizations' )