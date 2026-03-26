# MOCK S3

def generate_upload_url(inspection_id, image_id):
    key = f"{inspection_id}/{image_id}.jpg"

    url = f"http://localhost:5000/fake-upload/{key}"

    return url, key