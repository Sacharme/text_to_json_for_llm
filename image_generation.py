"""
Image Generation - Text to JSON
Handles image generation parameters with multiple categories
"""

IMAGE_CATEGORIES = {
    "Shot & Composition": {
        "fields": {
            "composition": "Composition",
            "camera_motion": "Camera Motion",
            "frame_rate": "Frame Rate",
            "film_grain": "Film Grain"
        }
    },
    "Subject & Character": {
        "fields": {
            "description": "Description",
            "wardrobe": "Wardrobe",
            "action": "Action"
        }
    },
    "Scene & Environment": {
        "fields": {
            "location": "Location",
            "time_of_day": "Time of Day",
            "lighting": "Lighting",
            "tone": "Tone"
        }
    },
    "Visual Details": {
        "fields": {
            "style": "Style",
            "color_palette": "Color Palette",
            "mood": "Mood"
        }
    },
    "Cinematography": {
        "fields": {
            "depth_of_field": "Depth of Field",
            "focus": "Focus",
            "exposure": "Exposure",
            "white_balance": "White Balance"
        }
    },
    "Actions": {
        "fields": {
            "actions": "Actions"
        }
    }
}


def get_image_categories():
    """Returns the image generation categories structure"""
    return IMAGE_CATEGORIES


def convert_to_json(data):
    """
    Converts the input data dictionary to a clean JSON structure
    Only includes fields that have values
    """
    import json

    result = {}
    for category, fields_data in data.items():
        category_data = {}
        for field_key, field_value in fields_data.items():
            if field_value and field_value.strip():  # Only include non-empty values
                category_data[field_key] = field_value.strip()

        if category_data:  # Only include category if it has data
            result[category] = category_data

    return json.dumps(result, indent=2, ensure_ascii=False)
