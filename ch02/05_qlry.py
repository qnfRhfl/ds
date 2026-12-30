"""
chapter 2 - 비교 와 논리 연산자
"""



점수 = int(input("점수: "))
출석 = int(input("출석: "))

print(점수 >= 60)
print(점수 == 75)
print(점수 != 75)
print(60 <= 점수 < 90)

print()
print(점수 >= 60 and 출석 >= 20)
print(점수 >= 60 or 출석 >= 20)
print(not (점수 >= 60))# 참 -> 거짓, 거짓 -> 참
print()
결과 = 점수 >= 60 
print("결과 =", 결과, ".자료형 =", type(결과).__name__)
