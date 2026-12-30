"""
챕터 1 실습 3 무작위와 시드
"""

import random # 난수를 생성하는 표준 라이브러리 모듈

random.seed(99) # 시드를 고정 - 실행할 때마다 같은 난수열이 생성

결과 = [random.randint(1, 6) for _ in range(10)] # 1~6 사이의 난수 10개 생성 후 리스트 에 삽입
print("10번 굴름:", 결과)
print("6이 나올 횟수:", 결과.count(6))
