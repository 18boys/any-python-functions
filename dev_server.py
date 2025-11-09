#!/usr/bin/env python3
"""
Development server for testing API locally (without Vercel)
"""

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import io
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.converter import MarkdownToDocxConverter

app = Flask(__name__, static_folder='public', static_url_path='')
CORS(app)


@app.route('/')
def index():
    """Serve the test page"""
    return app.send_static_file('index.html')


@app.route('/api/convert', methods=['POST'])
def convert():
    """Convert markdown to DOCX"""
    try:
        data = request.get_json()

        if not data or 'markdown' not in data:
            return jsonify({'error': 'Missing "markdown" field'}), 400

        markdown = data['markdown']

        if not markdown or not markdown.strip():
            return jsonify({'error': 'Markdown content cannot be empty'}), 400

        # Convert
        converter = MarkdownToDocxConverter()
        docx_bytes = converter.convert(markdown)

        # Return file
        return send_file(
            io.BytesIO(docx_bytes),
            mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            as_attachment=True,
            download_name='converted.docx'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({
        'status': 'ok',
        'message': 'Markdown to DOCX converter is running',
        'version': '2.0.0'
    })


if __name__ == '__main__':
    port = 5001
    print("=" * 60)
    print("Development Server - Markdown to DOCX Converter")
    print("=" * 60)
    print(f"\n📍 Web UI: http://localhost:{port}")
    print(f"📍 API: http://localhost:{port}/api/convert")
    print(f"📍 Health: http://localhost:{port}/api/health")
    print("\nPress Ctrl+C to stop\n")
    print("=" * 60)

    app.run(debug=True, host='0.0.0.0', port=port)
