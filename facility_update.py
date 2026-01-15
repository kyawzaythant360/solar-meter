# facility_update.py
import json
from db import SessionLocal
from models import FacilityInfo
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()
    try:
        facility_id = event["pathParameters"]["id"]
        body = json.loads(event["body"])

        facility = session.query(FacilityInfo).filter(
            FacilityInfo.facility_id == facility_id,
            FacilityInfo.del_fg == "0"
        ).first()

        if not facility:
            return error("Facility not found", 404)

        for field in [
            "facility_name",
            "facility_address",
            "city_info",
            "image_filename",
            "facility_status",
            "facility_manager_name",
            "facility_manager_mail",
            "facility_number"
        ]:
            if field in body:
                setattr(facility, field, body[field])

        session.commit()

        return success(message="Facility updated")

    except Exception as e:
        session.rollback()
        return error(str(e), 500)

    finally:
        session.close()
