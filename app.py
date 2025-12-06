"""
Text to JSON Generator - Web Application
Flask web server for converting text parameters to JSON format
"""

from flask import Flask, render_template, jsonify, request
import text_generation
import image_generation
import video_generation

app = Flask(__name__)

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/categories/<mode>')
def get_categories(mode):
    """Get categories for a specific mode"""
    if mode == 'text':
        categories = text_generation.get_text_categories()
    elif mode == 'image':
        categories = image_generation.get_image_categories()
    elif mode == 'video':
        categories = video_generation.get_video_categories()
    else:
        return jsonify({'error': 'Invalid mode'}), 400

    return jsonify(categories)

@app.route('/api/convert', methods=['POST'])
def convert_to_json():
    """Convert form data to JSON"""
    data = request.json
    mode = data.get('mode')
    form_data = data.get('data')

    if mode == 'text':
        json_output = text_generation.convert_to_json(form_data)
    elif mode == 'image':
        json_output = image_generation.convert_to_json(form_data)
    elif mode == 'video':
        json_output = video_generation.convert_to_json(form_data)
    else:
        return jsonify({'error': 'Invalid mode'}), 400

    return jsonify({'json': json_output})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

