import re
from konlpy.tag import Okt

def text_cleaning(text):
    # 한글과 공백을 제외한 문자 제거
    text = re.sub('[^가-힣\s]', '', text)
    return text

def get_pos(text):
    okt = Okt()
    pos = okt.pos(text)
    pos = ['{}/{}'.format(word, tag) for word, tag in pos]
    return pos