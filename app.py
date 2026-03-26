from flask import Flask, request, jsonify
from src.handlers import inspection, image

app = Flask(__name__)

@app.route("/inspection", methods=["POST"])
def create_inspection():
    data, status = inspection.create(request.json)
    return jsonify(data), status
@app.route("/warehouse/<wid>/inspections", methods=["GET"])
def get_by_warehouse(wid):
    return jsonify(inspection.get_by_warehouse(wid))

@app.route("/drone/<did>/inspections", methods=["GET"])
def get_by_drone(did):
    return jsonify(inspection.get_by_drone(did))

@app.route("/inspection/<iid>/upload-url", methods=["POST"])
def upload_url(iid):
    return jsonify(image.get_upload_url(iid))

@app.route("/inspection/image", methods=["POST"])
def save_image():
    return jsonify(image.save(request.json))

@app.route("/inspection/<iid>/images", methods=["GET"])
def get_images(iid):
    return jsonify(image.get_images(iid))

if __name__ == "__main__":
    app.run(debug=True)