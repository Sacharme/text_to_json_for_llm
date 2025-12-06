"""
Text Generation - Text to JSON
Handles text generation parameters with multiple categories
"""

TEXT_CATEGORIES = {
    "Content & Topic": {
        "fields": {
            "subject": "Subject",
            "keywords": "Keywords",
            "main_idea": "Main Idea"
        }
    },
    "Style & Tone": {
        "fields": {
            "writing_style": "Writing Style",
            "tone": "Tone",
            "mood": "Mood"
        }
    },
    "Structure": {
        "fields": {
            "format": "Format",
            "structure": "Structure",
            "length": "Length",
            "sections": "Sections"
        }
    },
    "Audience & Purpose": {
        "fields": {
            "target_audience": "Target Audience",
            "purpose": "Purpose",
            "reading_level": "Reading Level",
            "context": "Context"
        }
    },
    "Language Settings": {
        "fields": {
            "language": "Language",
            "formality": "Formality",
            "vocabulary": "Vocabulary",
            "grammar_style": "Grammar Style"
        }
    },
    "Creative Elements": {
        "fields": {
            "creativity": "Creativity Level",
            "rhetoric": "Rhetoric",
            "literary_devices": "Literary Devices"
        }
    }
}


def get_text_categories():
    """Returns the text generation categories structure"""
    return TEXT_CATEGORIES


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
