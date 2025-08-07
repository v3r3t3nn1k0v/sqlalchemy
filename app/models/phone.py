from pydantic import BaseModel
from sqlalchemy import Integer, Column , String , ForeignKey 
from app.db.session import Base
from sqlalchemy.orm import relationship

class Phone(Base):

    __tablename__ = 'phones'


    id = Column(Integer , primary_key=True, index=True)
    phone = Column(String , nullable=False)
    
    organization_id = Column(Integer , ForeignKey("organizations.id"))

    organization = relationship("Organization" , back_populates='phones')