from flask import Blueprint, jsonify

router = Blueprint("router", __name__)

@router.route("/status")
def status():
    return jsonify({"ok": True})