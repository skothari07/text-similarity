from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import re
from collections import Counter

app = Flask(__name__)
CORS(app)

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-z0-9\s]', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text

def jaccard_similarity(text1, text2):
    words1 = set(preprocess_text(text1).split())
    words2 = set(preprocess_text(text2).split())
    
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union) if len(union) > 0 else 0.0

def get_common_words(text1, text2, top_n=20):
    words1 = preprocess_text(text1).split()
    words2 = preprocess_text(text2).split()
    
    # Get word frequencies
    freq1 = Counter(words1)
    freq2 = Counter(words2)
    
    # Find common words
    common = set(freq1.keys()).intersection(set(freq2.keys()))
    
    # Remove common stop words
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                  'of', 'with', 'is', 'was', 'are', 'were', 'be', 'been', 'being',
                  'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should',
                  'can', 'could', 'may', 'might', 'must', 'this', 'that', 'these', 'those'}
    
    common = common - stop_words
    
    # Sort by combined frequency
    common_sorted = sorted(common, key=lambda w: freq1[w] + freq2[w], reverse=True)
    
    return common_sorted[:top_n]

@app.route('/api/compare', methods=['POST'])
def compare_texts():
    try:
        data = request.json
        text1 = data.get('text1', '').strip()
        text2 = data.get('text2', '').strip()
        
        if not text1 or not text2:
            return jsonify({'error': 'Both texts are required'}), 400
        
        # Calculate Cosine Similarity using TF-IDF
        vectorizer = TfidfVectorizer()
        try:
            tfidf_matrix = vectorizer.fit_transform([text1, text2])
            cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        except:
            cosine_sim = 0.0
        
        # Calculate Jaccard Similarity
        jaccard_sim = jaccard_similarity(text1, text2)
        
        # Calculate overall similarity (weighted average)
        overall_similarity = (cosine_sim * 0.6) + (jaccard_sim * 0.4)
        
        # Interpret the result
        if overall_similarity >= 0.7:
            interpretation = "High Similarity"
        elif overall_similarity >= 0.4:
            interpretation = "Medium Similarity"
        else:
            interpretation = "Low Similarity"
        
        # Get common words
        common_words = get_common_words(text1, text2)
        
        result = {
            'similarity_score': float(overall_similarity),
            'cosine_similarity': float(cosine_sim),
            'jaccard_similarity': float(jaccard_sim),
            'interpretation': interpretation,
            'common_words': common_words,
            'text1_length': len(text1),
            'text2_length': len(text2),
            'text1_words': len(text1.split()),
            'text2_words': len(text2.split())
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])

def health_check():
    return jsonify({'status': 'healthy', 'message': 'Text Similarity API is running'})

if __name__ == '__main__':
    print("=" * 50)
    print("Text Similarity Checker API")
    print("=" * 50)
    print("Endpoints:")
    print("  POST /api/compare - Compare two texts")
    print("  GET  /api/health  - Health check")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5001, debug=True) 