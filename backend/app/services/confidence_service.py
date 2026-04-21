CONFIDENCE_THRESHOLD = 0.8

def evaluate_fields(fields: dict):
    review_needed = False

    for field in fields.values():
        conf = field.get("confidence", 1)
        field["needs_review"] = conf < CONFIDENCE_THRESHOLD

        if field["needs_review"]:
            review_needed = True

    return fields, review_needed