"""
Vercel API endpoint for health check
"""

import json


def handler(request, context=None):
    """
    Health check endpoint

    Args:
        request: HTTP request object
        context: Request context (optional)

    Returns:
        HTTP response with health status
    """
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({
            'status': 'ok',
            'message': 'Markdown to DOCX converter is running',
            'version': '2.0.0'
        })
    }
