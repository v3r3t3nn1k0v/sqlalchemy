from sqlalchemy import Column , Integer , String , Float , ForeignKey
from app.db.session import Base 
from sqlalchemy.orm import relationship

class Building(Base): 

    __tablename__ = 'buildings'
    id = Column(Integer , primary_key=True , index=True)
    adress = Column(String , nullable=False)

    
    longitude = Column(Float, nullable=False)
    latitude = Column(Float , nullable=False)

    organizations = relationship("Organization" , back_populates="building")
