"""
Vercel API endpoint for Markdown to DOCX conversion
"""

import sys
import os
import json
from io import BytesIO

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.converter import MarkdownToDocxConverter


def handler(request, context=None):
    """
    Vercel serverless function handler

    Args:
        request: HTTP request object
        context: Request context (optional)

    Returns:
        HTTP response
    """
    # Only allow POST
    if request.method != 'POST':
        return {
            'statusCode': 405,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': 'Method not allowed. Use POST.'})
        }

    try:
        # Parse request body
        if hasattr(request, 'body'):
            body = request.body
            if isinstance(body, bytes):
                body = body.decode('utf-8')
        elif hasattr(request, 'get_json'):
            body = json.dumps(request.get_json())
        else:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Invalid request body'})
            }

        # Parse JSON
        data = json.loads(body) if isinstance(body, str) else body

        # Validate input
        if 'markdown' not in data:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Missing "markdown" field in request body'})
            }

        markdown_content = data['markdown']

        if not markdown_content or not markdown_content.strip():
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Markdown content cannot be empty'})
            }

        # Convert markdown to docx
        try:
            converter = MarkdownToDocxConverter()
            docx_bytes = converter.convert(markdown_content)
        except RuntimeError as e:
            error_msg = str(e)
            if "Pandoc is not installed" in error_msg:
                return {
                    'statusCode': 500,
                    'headers': {'Content-Type': 'application/json'},
                    'body': json.dumps({'error': 'Pandoc is not installed on the server. Please install it from https://pandoc.org/installing.html'})
                }
            else:
                return {
                    'statusCode': 500,
                    'headers': {'Content-Type': 'application/json'},
                    'body': json.dumps({'error': f'Conversion error: {error_msg}'})
                }

        # Return DOCX file
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
                'Content-Disposition': 'attachment; filename="converted.docx"',
                'Content-Length': str(len(docx_bytes))
            },
            'body': docx_bytes,
            'isBase64Encoded': False
        }

    except json.JSONDecodeError:
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': 'Invalid JSON in request body'})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': f'Conversion error: {str(e)}'})
        }
