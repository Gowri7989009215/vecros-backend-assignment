def validate_create_inspection(body):
    if "warehouse_id" not in body or "drone_id" not in body:
        return False, "warehouse_id and drone_id required"
    return True, None