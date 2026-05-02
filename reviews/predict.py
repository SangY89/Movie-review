import pickle
import os
from django.conf import settings
from .textutil import text_cleaning, get_pos

BASE_DIR = settings.BASE_DIR
MODEL_DIR = os.path.join(BASE_DIR, 'model')

lr = pickle.load(open(os.path.join(MODEL_DIR, "lregression.rl"), 'rb'))
texttoindex = pickle.load(open(os.path.join(MODEL_DIR, "texttoindex.h5"), 'rb'))
indextotext = pickle.load(open(os.path.join(MODEL_DIR, "indextotext.h5"), 'rb'))

def predict_rating(text):
    # 텍스트 전처리
    cleaned_text = text_cleaning(text)
    text_okt = get_pos(cleaned_text)
    
    # 감성 점수 계산
    sentiment_score = 0
    for tt in text_okt:
        word = tt.split("/")[0]
        if word in texttoindex:
            cofindex = texttoindex[word]
            sentiment_score += indextotext[cofindex]
    
    # 감성 점수를 1-10 척도로 변환
    normalized_score = (sentiment_score + 5) / 10  # -5에서 5 사이의 값을 0에서 1 사이로 정규화
    rating = max(1, min(10, round(normalized_score * 9 + 1)))  # 1-10 사이의 정수로 변환
    
    return rating

# def display_star_rating(rating):
#     full_stars = "★" * int(rating)
#     half_star = "☆" if rating % 1 >= 0.5 else ""
#     empty_stars = "☆" * (10 - int(rating) - (1 if half_star else 0))
#     return full_stars + half_star + empty_stars