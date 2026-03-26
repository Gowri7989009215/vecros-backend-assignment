# MOCK DATABASE (NO AWS)

db = []

def create_inspection(warehouse_id, drone_id, inspection_id, timestamp):
    db.append({
        "PK": f"WAREHOUSE#{warehouse_id}",
        "SK": f"INSPECTION#{inspection_id}",
        "drone_id": drone_id,
        "created_at": timestamp
    })

    db.append({
        "PK": f"DRONE#{drone_id}",
        "SK": f"INSPECTION#{inspection_id}",
        "warehouse_id": warehouse_id,
        "created_at": timestamp
    })


def get_by_pk(pk):
    return [item for item in db if item["PK"] == pk]


def save_image(inspection_id, image_key):
    db.append({
        "PK": f"INSPECTION#{inspection_id}",
        "SK": f"IMAGE#{image_key}",
        "image_key": image_key
    })