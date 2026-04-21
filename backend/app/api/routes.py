from fastapi import APIRouter
from bson import ObjectId
from app.db.mongo import forms_col, documents_col

router = APIRouter()

@router.get("/validation/queue")
def validation_queue():
    forms = forms_col.find({"needs_human_validation": True})
    return [{"form_id": str(f["_id"])} for f in forms]


@router.get("/forms/{form_id}/review")
def review_form(form_id: str):
    form = forms_col.find_one({"_id": ObjectId(form_id)})
    doc = documents_col.find_one({"_id": ObjectId(form["document_id"])})

    fields = []
    for name, f in form["fields"].items():
        if f.get("needs_review"):
            fields.append({
                "name": name,
                "value": f.get("value"),
                "confidence": f.get("confidence")
            })

    return {
        "form_id": form_id,
        "image_url": doc["files"]["processed"],
        "fields": fields
    }


@router.post("/forms/{form_id}/validate")
def validate_form(form_id: str, payload: dict):
    updates = {}

    for field, value in payload["fields"].items():
        updates[f"fields.{field}.value"] = value
        updates[f"fields.{field}.needs_review"] = False
        updates[f"fields.{field}.corrected"] = True

    forms_col.update_one(
        {"_id": ObjectId(form_id)},
        {"$set": updates}
    )

    return {"status": "validated"}