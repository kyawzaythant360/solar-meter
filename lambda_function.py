import json
from sqlalchemy import func
from db import SessionLocal
from models import EnergyUsage
from response import success, error

def lambda_handler(event, context):
    session = SessionLocal()

    try:
        facility_id = event["pathParameters"]["id"]
        params = event.get("queryStringParameters") or {}

        filter_type = params.get("filter", "daily")
        date_from = params.get("from")
        date_to = params.get("to")

        # -----------------------------------
        # Dynamic grouping for frontend
        # -----------------------------------
        if filter_type == "hourly":
            group_col = func.date_trunc("hour", EnergyUsage.data_create_date)
            time_unit = "hour"
        elif filter_type == "monthly":
            group_col = func.date_trunc("month", EnergyUsage.data_create_date)
            time_unit = "month"
        else:
            group_col = func.date_trunc("day", EnergyUsage.data_create_date)
            time_unit = "day"

        query = (
            session.query(
                group_col.label("label"),
                func.sum(EnergyUsage.generated_energy).label("generated"),
                func.sum(EnergyUsage.bought_energy).label("bought"),
                func.sum(EnergyUsage.sold_energy).label("sold"),
                func.sum(EnergyUsage.generated_energy_total).label("total"),
            )
            .filter(
                EnergyUsage.product_id == facility_id,
                EnergyUsage.del_flg == "0"
            )
        )

        if date_from:
            query = query.filter(EnergyUsage.data_create_date >= date_from)

        if date_to:
            query = query.filter(EnergyUsage.data_create_date <= date_to)

        rows = (
            query.group_by("label")
                 .order_by("label")
                 .all()
        )

        # -----------------------------------
        # Frontend-friendly response
        # -----------------------------------
        response_data = {
            "filter": filter_type,
            "time_unit": time_unit,
            "labels": [],
            "series": [
                {"name": "Generated Energy", "key": "generated", "data": []},
                {"name": "Bought Energy", "key": "bought", "data": []},
                {"name": "Sold Energy", "key": "sold", "data": []},
                {"name": "Total Generated", "key": "total", "data": []},
            ]
        }

        for row in rows:
            response_data["labels"].append(row.label.isoformat())
            response_data["series"][0]["data"].append(row.generated or 0)
            response_data["series"][1]["data"].append(row.bought or 0)
            response_data["series"][2]["data"].append(row.sold or 0)
            response_data["series"][3]["data"].append(row.total or 0)

        return success(response_data)

    except Exception as e:
        return error(str(e), 500)

    finally:
        session.close()
