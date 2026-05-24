"""
NeuroHire AI - Flask API Server
REST API for emotion detection and career prediction
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import cv2
import numpy as np
import base64
from ml_model import NeuroHireAI
import json

app = Flask(__name__)
CORS(app)

# Initialize NeuroHire AI
neurohire = NeuroHireAI()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

@app.route('/api/analyze-frame', methods=['POST'])
def analyze_frame():
    """Analyze single video frame"""
    try:
        data = request.json
        image_data = data.get('image')
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data.split(',')[1])
        nparr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Process frame
        results = neurohire.process_video_stream(frame)
        
        return jsonify({
            'success': True,
            'results': results,
            'frame_count': len(neurohire.emotion_history)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/personality', methods=['GET'])
def get_personality():
    """Get personality analysis"""
    try:
        personality = neurohire.get_personality_analysis()
        
        if personality is None:
            return jsonify({
                'success': False,
                'message': 'Not enough data. Please continue analysis.'
            }), 400
        
        return jsonify({
            'success': True,
            'personality': personality
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/careers', methods=['GET'])
def get_careers():
    """Get career recommendations"""
    try:
        careers = neurohire.get_career_recommendations()
        
        if careers is None:
            return jsonify({
                'success': False,
                'message': 'Not enough data. Please continue analysis.'
            }), 400
        
        return jsonify({
            'success': True,
            'careers': careers
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/report', methods=['GET'])
def generate_report():
    """Generate comprehensive report"""
    try:
        report = neurohire.generate_report()
        
        if report is None:
            return jsonify({
                'success': False,
                'message': 'Not enough data. Please continue analysis.'
            }), 400
        
        return jsonify({
            'success': True,
            'report': report
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/reset', methods=['POST'])
def reset_analysis():
    """Reset analysis session"""
    try:
        global neurohire
        neurohire = NeuroHireAI()
        
        return jsonify({
            'success': True,
            'message': 'Analysis session reset'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'NeuroHire AI',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    print("="*60)
    print("NeuroHire AI - API Server")
    print("="*60)
    print("Server starting on http://localhost:5000")
    print("API Endpoints:")
    print("  POST /api/analyze-frame - Analyze video frame")
    print("  GET  /api/personality   - Get personality analysis")
    print("  GET  /api/careers       - Get career recommendations")
    print("  GET  /api/report        - Generate full report")
    print("  POST /api/reset         - Reset analysis session")
    print("="*60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
