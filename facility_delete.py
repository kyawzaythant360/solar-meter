# facility_delete.py
from db import SessionLocal
from models import FacilityInfo
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()
    try:
        facility_id = event["pathParameters"]["id"]

        facility = session.query(FacilityInfo).filter(
            FacilityInfo.facility_id == facility_id,
            FacilityInfo.del_fg == "0"
        ).first()

        if not facility:
            return error("Facility not found", 404)

        facility.del_fg = "1"
        session.commit()

        return success(message="Facility deleted")

    except Exception as e:
        session.rollback()
        return error(str(e), 500)

    finally:
        session.close()
