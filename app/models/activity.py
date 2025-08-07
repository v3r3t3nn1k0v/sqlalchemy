from app.db.session import Base 
from sqlalchemy import Column , Integer , ForeignKey , String
from sqlalchemy.orm import relationship

class Activity(Base): 
    __tablename__ = 'activities'
    id = Column(Integer , primary_key=True)
    name = Column(String , nullable=False)
    level  = Column(Integer , default=1)

    parent_id = Column(Integer , ForeignKey("activities.id"), nullable=True)

    children = relationship("Activity" , back_populates='parent')
    parent = relationship("Activity", remote_side=[id], back_populates="children")

    organizations = relationship("Organization",  secondary="organization_activities", back_populates='activities')

class OrganizationsActivities(Base):
    __tablename__='organization_activities'

    organization_id = Column(Integer, ForeignKey("organizations.id"), primary_key=True)
    activity_id = Column(Integer , ForeignKey("activities.id"), primary_key=True)