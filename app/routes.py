from flask import Blueprint, request, jsonify
from .db import db
from .models import Note

bp = Blueprint("notes", __name__)

@bp.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()
    note = Note(title=data.get("title"), content=data.get("content"))
    db.session.add(note)
    db.session.commit()
    return jsonify({"id": note.id, "title": note.title, "content": note.content}), 201

@bp.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.all()
    return jsonify([{"id": n.id, "title": n.title, "content": n.content} for n in notes])

