import json
import uuid
from datetime import datetime
from src.utils.response import success_response, error_response
from src.utils.validator import validate_create_inspection
from src.services.dynamodb_service import create_inspection, get_by_pk

def create(event, context=None):
    try:
        body = event
        valid, msg = validate_create_inspection(body)

        if not valid:
            return error_response(msg)

        inspection_id = str(uuid.uuid4())
        timestamp = datetime.utcnow().isoformat()

        create_inspection(
            body["warehouse_id"],
            body["drone_id"],
            inspection_id,
            timestamp
        )

        return success_response({"inspection_id": inspection_id}, 201)

    except Exception as e:
        return error_response(str(e), 500)


def get_by_warehouse(warehouse_id):
    try:
        items = get_by_pk(f"WAREHOUSE#{warehouse_id}")
        return success_response(items)
    except Exception as e:
        return error_response(str(e), 500)


def get_by_drone(drone_id):
    try:
        items = get_by_pk(f"DRONE#{drone_id}")
        return success_response(items)
    except Exception as e:
        return error_response(str(e), 500)