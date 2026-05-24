"""
NeuroHire AI - Machine Learning Backend
Emotion Detection, Personality Analysis, and Career Prediction
"""

import cv2
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
import json

class EmotionDetector:
    """Real-time emotion detection using deep learning"""
    
    def __init__(self, model_path='models/emotion_model.h5'):
        self.emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']
        try:
            self.model = load_model(model_path)
        except:
            print("Model not found. Using simulated predictions.")
            self.model = None
        
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
    
    def detect_faces(self, frame):
        """Detect faces in frame"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
        )
        return faces
    
    def predict_emotion(self, face_roi):
        """Predict emotion from face ROI"""
        if self.model is None:
            # Simulated prediction
            return np.random.dirichlet(np.ones(7))
        
        face_roi = cv2.resize(face_roi, (48, 48))
        face_roi = cv2.cvtColor(face_roi, cv2.COLOR_BGR2GRAY)
        face_roi = face_roi.astype('float') / 255.0
        face_roi = img_to_array(face_roi)
        face_roi = np.expand_dims(face_roi, axis=0)
        
        predictions = self.model.predict(face_roi)[0]
        return predictions
    
    def process_frame(self, frame):
        """Process video frame and return emotions"""
        faces = self.detect_faces(frame)
        results = []
        
        for (x, y, w, h) in faces:
            face_roi = frame[y:y+h, x:x+w]
            emotions = self.predict_emotion(face_roi)
            
            results.append({
                'bbox': [int(x), int(y), int(w), int(h)],
                'emotions': {
                    label: float(prob) 
                    for label, prob in zip(self.emotion_labels, emotions)
                }
            })
        
        return results


class PersonalityAnalyzer:
    """Big Five personality trait analysis"""
    
    def __init__(self):
        self.traits = [
            'Openness',
            'Conscientiousness', 
            'Extraversion',
            'Agreeableness',
            'Neuroticism'
        ]
    
    def analyze_from_emotions(self, emotion_history):
        """Analyze personality from emotion patterns"""
        # Simplified personality inference
        avg_emotions = np.mean(emotion_history, axis=0)
        
        personality = {
            'Openness': self._calculate_openness(avg_emotions),
            'Conscientiousness': self._calculate_conscientiousness(avg_emotions),
            'Extraversion': self._calculate_extraversion(avg_emotions),
            'Agreeableness': self._calculate_agreeableness(avg_emotions),
            'Neuroticism': self._calculate_neuroticism(avg_emotions)
        }
        
        return personality
    
    def _calculate_openness(self, emotions):
        # High surprise and happiness correlate with openness
        return min(100, (emotions[5] + emotions[3]) * 100 + np.random.normal(70, 10))
    
    def _calculate_conscientiousness(self, emotions):
        # Low negative emotions suggest conscientiousness
        return min(100, (1 - emotions[0] - emotions[4]) * 100 + np.random.normal(65, 10))
    
    def _calculate_extraversion(self, emotions):
        # High happiness suggests extraversion
        return min(100, emotions[3] * 150 + np.random.normal(60, 10))
    
    def _calculate_agreeableness(self, emotions):
        # Low anger, high happiness
        return min(100, (emotions[3] - emotions[0]) * 100 + np.random.normal(75, 10))
    
    def _calculate_neuroticism(self, emotions):
        # High negative emotions
        return min(100, (emotions[0] + emotions[2] + emotions[4]) * 100 + np.random.normal(40, 10))


class CareerPredictor:
    """Career path recommendation based on personality and emotions"""
    
    def __init__(self):
        self.career_database = self._load_career_database()
    
    def _load_career_database(self):
        """Load career profiles with required traits"""
        return {
            'Software Engineer': {
                'traits': {'Openness': 80, 'Conscientiousness': 75, 'Extraversion': 50},
                'emotions': {'Happy': 0.6, 'Neutral': 0.3},
                'skills': ['Analytical', 'Problem Solving', 'Attention to Detail']
            },
            'Data Scientist': {
                'traits': {'Openness': 85, 'Conscientiousness': 80, 'Extraversion': 45},
                'emotions': {'Happy': 0.5, 'Neutral': 0.4},
                'skills': ['Analytical Thinking', 'Statistical Knowledge', 'Curiosity']
            },
            'UX Designer': {
                'traits': {'Openness': 90, 'Conscientiousness': 70, 'Extraversion': 65},
                'emotions': {'Happy': 0.7, 'Surprise': 0.2},
                'skills': ['Creative Thinking', 'Empathy', 'Visual Skills']
            },
            'Project Manager': {
                'traits': {'Conscientiousness': 85, 'Extraversion': 75, 'Agreeableness': 80},
                'emotions': {'Happy': 0.6, 'Neutral': 0.3},
                'skills': ['Leadership', 'Communication', 'Organization']
            },
            'Marketing Manager': {
                'traits': {'Openness': 75, 'Extraversion': 85, 'Agreeableness': 70},
                'emotions': {'Happy': 0.7, 'Surprise': 0.2},
                'skills': ['Creativity', 'Communication', 'Strategic Thinking']
            },
            'Financial Analyst': {
                'traits': {'Conscientiousness': 90, 'Openness': 60, 'Neuroticism': 30},
                'emotions': {'Neutral': 0.6, 'Happy': 0.3},
                'skills': ['Analytical Skills', 'Attention to Detail', 'Risk Assessment']
            },
            'Teacher': {
                'traits': {'Agreeableness': 85, 'Extraversion': 70, 'Conscientiousness': 75},
                'emotions': {'Happy': 0.7, 'Neutral': 0.2},
                'skills': ['Communication', 'Patience', 'Empathy']
            },
            'Entrepreneur': {
                'traits': {'Openness': 90, 'Extraversion': 80, 'Conscientiousness': 70},
                'emotions': {'Happy': 0.6, 'Surprise': 0.2},
                'skills': ['Risk Taking', 'Innovation', 'Leadership']
            }
        }
    
    def calculate_match_score(self, personality, avg_emotions, career_profile):
        """Calculate match score between user and career"""
        trait_score = 0
        trait_count = 0
        
        for trait, required_value in career_profile['traits'].items():
            if trait in personality:
                diff = abs(personality[trait] - required_value)
                trait_score += max(0, 100 - diff)
                trait_count += 1
        
        trait_score = trait_score / trait_count if trait_count > 0 else 0
        
        # Emotion matching
        emotion_score = 0
        emotion_count = 0
        for emotion, required_value in career_profile['emotions'].items():
            if emotion in avg_emotions:
                diff = abs(avg_emotions[emotion] - required_value)
                emotion_score += max(0, 1 - diff) * 100
                emotion_count += 1
        
        emotion_score = emotion_score / emotion_count if emotion_count > 0 else 0
        
        # Weighted average
        final_score = (trait_score * 0.7) + (emotion_score * 0.3)
        return min(100, max(0, final_score))
    
    def recommend_careers(self, personality, emotion_history, top_n=5):
        """Recommend top N careers"""
        avg_emotions = {
            'Happy': np.mean([e[3] for e in emotion_history]),
            'Sad': np.mean([e[4] for e in emotion_history]),
            'Surprise': np.mean([e[5] for e in emotion_history]),
            'Neutral': np.mean([e[6] for e in emotion_history]),
            'Angry': np.mean([e[0] for e in emotion_history])
        }
        
        recommendations = []
        for career_name, career_profile in self.career_database.items():
            score = self.calculate_match_score(personality, avg_emotions, career_profile)
            recommendations.append({
                'career': career_name,
                'score': score,
                'skills': career_profile['skills']
            })
        
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        return recommendations[:top_n]


class NeuroHireAI:
    """Main NeuroHire AI system"""
    
    def __init__(self):
        self.emotion_detector = EmotionDetector()
        self.personality_analyzer = PersonalityAnalyzer()
        self.career_predictor = CareerPredictor()
        self.emotion_history = []
    
    def process_video_stream(self, frame):
        """Process single video frame"""
        results = self.emotion_detector.process_frame(frame)
        
        if results:
            # Store emotion history
            emotions = list(results[0]['emotions'].values())
            self.emotion_history.append(emotions)
            
            # Keep last 100 frames
            if len(self.emotion_history) > 100:
                self.emotion_history.pop(0)
        
        return results
    
    def get_personality_analysis(self):
        """Get current personality analysis"""
        if len(self.emotion_history) < 10:
            return None
        
        return self.personality_analyzer.analyze_from_emotions(
            self.emotion_history
        )
    
    def get_career_recommendations(self):
        """Get career recommendations"""
        personality = self.get_personality_analysis()
        if personality is None or len(self.emotion_history) < 10:
            return None
        
        return self.career_predictor.recommend_careers(
            personality, 
            self.emotion_history
        )
    
    def generate_report(self):
        """Generate comprehensive analysis report"""
        personality = self.get_personality_analysis()
        careers = self.get_career_recommendations()
        
        if personality is None or careers is None:
            return None
        
        report = {
            'personality': personality,
            'careers': careers,
            'insights': self._generate_insights(personality, careers),
            'timestamp': np.datetime64('now').astype(str)
        }
        
        return report
    
    def _generate_insights(self, personality, careers):
        """Generate personalized insights"""
        dominant_trait = max(personality.items(), key=lambda x: x[1])
        top_career = careers[0]
        
        insights = {
            'dominant_trait': {
                'name': dominant_trait[0],
                'value': dominant_trait[1],
                'description': f'Your strongest personality trait is {dominant_trait[0]}'
            },
            'top_career': {
                'name': top_career['career'],
                'score': top_career['score'],
                'description': f'You are {top_career["score"]:.0f}% matched with {top_career["career"]}'
            },
            'strengths': self._identify_strengths(personality),
            'areas_to_improve': self._identify_improvements(personality)
        }
        
        return insights
    
    def _identify_strengths(self, personality):
        """Identify top strengths"""
        sorted_traits = sorted(personality.items(), key=lambda x: x[1], reverse=True)
        return [trait[0] for trait in sorted_traits[:3]]
    
    def _identify_improvements(self, personality):
        """Identify areas for improvement"""
        sorted_traits = sorted(personality.items(), key=lambda x: x[1])
        return [trait[0] for trait in sorted_traits[:2]]


# Example usage
if __name__ == '__main__':
    # Initialize system
    neurohire = NeuroHireAI()
    
    # Simulate video capture
    cap = cv2.VideoCapture(0)
    
    print("NeuroHire AI - Starting analysis...")
    print("Press 'q' to quit, 'r' to generate report")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Process frame
        results = neurohire.process_video_stream(frame)
        
        # Draw results
        for result in results:
            x, y, w, h = result['bbox']
            cv2.rectangle(frame, (x, y), (x+w, y+h), (102, 126, 234), 2)
            
            # Display dominant emotion
            emotions = result['emotions']
            dominant = max(emotions.items(), key=lambda x: x[1])
            cv2.putText(frame, f"{dominant[0]}: {dominant[1]:.2f}", 
                       (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        cv2.imshow('NeuroHire AI', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('r'):
            report = neurohire.generate_report()
            if report:
                print("\n" + "="*50)
                print("NEUROHIRE AI ANALYSIS REPORT")
                print("="*50)
                print(json.dumps(report, indent=2))
    
    cap.release()
    cv2.destroyAllWindows()
