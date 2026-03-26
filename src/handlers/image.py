import uuid
from src.services.s3_service import generate_upload_url
from src.services.dynamodb_service import get_by_pk, save_image
from src.utils.response import success_response, error_response

def get_upload_url(inspection_id):
    try:
        image_id = str(uuid.uuid4())
        url, key = generate_upload_url(inspection_id, image_id)

        return success_response({
            "upload_url": url,
            "image_key": key
        })

    except Exception as e:
        return error_response(str(e), 500)


def save(body):
    try:
        save_image(body["inspection_id"], body["image_key"])
        return success_response({"message": "saved"})
    except Exception as e:
        return error_response(str(e), 500)


def get_images(inspection_id):
    try:
        items = get_by_pk(f"INSPECTION#{inspection_id}")
        return success_response(items)
    except Exception as e:
        return error_response(str(e), 500)