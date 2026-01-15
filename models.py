# models.py
from sqlalchemy import Column, String, Integer, TIMESTAMP, CHAR
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class FacilityInfo(Base):
    __tablename__ = "facility_info"

    facility_id = Column(CHAR(6), primary_key=True)
    facility_type = Column(CHAR(1))
    eco_company_id = Column(String(8))
    eco_company_password = Column(String(16))
    facility_name = Column(String(30))
    facility_address = Column(String(30))
    city_info = Column(String(50))
    image_filename = Column(String(50))
    facility_status = Column(CHAR(1))
    facility_manager_name = Column(String(20))
    facility_manager_mail = Column(String(254))
    facility_number = Column(String(3))
    del_fg = Column(CHAR(1), default="0")
    created_by = Column(String(30))
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())

class EnergyUsage(Base):
    __tablename__ = "energy_usage"

    product_id = Column(String, primary_key=True)
    data_create_date = Column(TIMESTAMP, primary_key=True)

    generated_energy = Column(Integer)
    bought_energy = Column(Integer)
    sold_energy = Column(Integer)
    generated_energy_total = Column(Integer)

    del_flg = Column(CHAR(1), default="0")

    created_by = Column(String)
    created_at = Column(TIMESTAMP, server_default=func.now())
    updated_by = Column(String)
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())