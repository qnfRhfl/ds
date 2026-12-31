age = ""
time = ""
price = [0, 7000, 9000, 12000, 6000]

while age == "":
    age =  input("나이를 입력해 주세요: ").strip()
    if not age.isdigit():
        print(f"{age}!를 입력하셨습니다. 나이를 숫자나 정수로 입력해주세요")
        age =""
        continue
    else:
        age = int(age)
        if age > 120:
            print("저희 극장 입장연령 초과 이십니다.")
            age = ""
            continue

while time == "":
    time = input("상영시간을 입력해 주세요: ").strip()
    if not time.isdigit():
        print(f"{time} 대신 0~23 사이에 '숫자'를 입력해 주세요")
        time =""
        continue
    else:
        time = int(time)
        if time >= 24:
            print(f"0~23시 사이에 숫자를 골라주세요 {time}시는 없습니다.")
            time=""
            continue
if age <= 6:
    ageran = "영유아"
    agepri = price[0]
elif age <= 12:
    ageran = "어린이"
    agepri = price[1]
elif age <= 18:
    ageran = "청소년"
    agepri = price[2]
elif age <= 64:
    ageran = "일반"
    agepri = price[3]
else:
    ageran = "경로"
    agepri = price[4]

print("="*32)
print(f"{'한빛시네마 입장권':>16}")
print("-"*32)
print(f"관람객  : {ageran}({age}세)")
print(f"상영 시각 : {time:02d}시")
print(f"기본 요금 : {agepri:,}원")
if 0 <= time <= 9:
    mors = int(agepri * -0.2)
    print(f"조조 할인 : {mors:,}원")
    fullprice = agepri + mors
else:
    mors = "해당없음"
    print(f"조조 할인 : {mors}")
    fullprice = agepri
print("-"*32)
print(f"결제금액 : {fullprice:,}")
print("="*32)
