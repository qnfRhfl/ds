"""
chapter 2  - input의 반환값
"""
값 = input("나이: ") # 입력한 내용은 항상 str

print("입력값 :", repr(값)) # repr() - 문자열이면 ''까지 출력
print("자료형 :", type(값).__name__) # __name__ - 자료형 이름만 출력
print("길이 :", len(값)) # len() - 문자열 길이 출력
print()
print("문자열로 더한 결과: ", 값 + "1")
print("정수로 더한 결과: ", int(값) + 1)