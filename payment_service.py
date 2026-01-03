# REQ-101: 기본 결제 정책
# 1회 결제 한도는 10,000원으로 제한한다.

def process_payment(amount):
    limit = 50000 # 정책 변경: 한도 상향 조정
    if amount > limit:
        return "ERROR: LIMIT_EXCEEDED"
    return "SUCCESS"
