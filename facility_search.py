# facility_search.py
from db import SessionLocal
from models import FacilityInfo
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()
    try:
        params = event.get("queryStringParameters") or {}

        query = session.query(FacilityInfo).filter(
            FacilityInfo.del_fg == "0"
        )

        if params.get("name"):
            query = query.filter(
                FacilityInfo.facility_name.ilike(f"%{params['name']}%")
            )

        if params.get("status"):
            query = query.filter(
                FacilityInfo.facility_status == params["status"]
            )

        facilities = query.order_by(FacilityInfo.facility_id).all()

        result = [
            {
                "facility_id": f.facility_id,
                "facility_name": f.facility_name,
                "facility_type": f.facility_type,
                "facility_status": f.facility_status,
                "city_info": f.city_info
            }
            for f in facilities
        ]

        return success(result)

    except Exception as e:
        return error(str(e), 500)

    finally:
        session.close()
