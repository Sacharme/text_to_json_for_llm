"""
Video Generation - Text to JSON
Handles video generation parameters with multiple categories
"""

VIDEO_CATEGORIES = {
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
    "Audio & Sound": {
        "fields": {
            "ambient_sound": "Ambient Sound",
            "dialogue_speech": "Dialogue/Speech",
            "background_music": "Background Music",
            "sound_effects": "Sound Effects"
        }
    },
    "Motion & Animation": {
        "fields": {
            "camera_movement": "Camera Movement",
            "subject_movement": "Subject Movement",
            "speed_tempo": "Speed/Tempo",
            "duration": "Duration"
        }
    },
    "Video Style": {
        "fields": {
            "video_format": "Video Format",
            "transitions": "Transitions",
            "visual_effects": "Visual Effects",
            "aspect_ratio": "Aspect Ratio"
        }
    }
}


def get_video_categories():
    """Returns the video generation categories structure"""
    return VIDEO_CATEGORIES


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
