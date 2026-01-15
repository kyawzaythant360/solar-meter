# facility_update_init.py
from db import SessionLocal
from models import FacilityInfo
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()
    try:
        facility_id = event["pathParameters"]["id"]

        facility = (
            session.query(FacilityInfo)
            .filter(
                FacilityInfo.facility_id == facility_id,
                FacilityInfo.del_fg == "0"
            )
            .first()
        )

        if not facility:
            return error("Facility not found", 404)

        data = facility.__dict__
        data.pop("_sa_instance_state")

        return success(data)

    except Exception as e:
        return error(str(e), 500)

    finally:
        session.close()
