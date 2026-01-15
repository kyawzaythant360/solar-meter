# facility_register.py
import json
from db import SessionLocal
from models import FacilityInfo
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()
    try:
        body = json.loads(event["body"])

        facility = FacilityInfo(
            facility_id=body["facility_id"],
            facility_type=body["facility_type"],
            eco_company_id=body["eco_company_id"],
            eco_company_password=body["eco_company_password"],
            facility_name=body["facility_name"],
            facility_address=body.get("facility_address"),
            city_info=body.get("city_info"),
            image_filename=body.get("image_filename"),
            facility_status=body.get("facility_status", "1"),
            facility_manager_name=body.get("facility_manager_name"),
            facility_manager_mail=body.get("facility_manager_mail"),
            facility_number=body.get("facility_number"),
            created_by=body.get("created_by"),
            del_fg="0"
        )

        session.add(facility)
        session.commit()

        return success(message="Facility registered", status_code=201)

    except Exception as e:
        session.rollback()
        return error(str(e), 500)

    finally:
        session.close()
