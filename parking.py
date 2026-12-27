FREE_HOUSE = 2
RATE = 6
DAIL_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_free(house):
    if house <= FREE_HOUSE:
        return 0
    fee = RATE * (house - FREE_HOUSE)
    if fee > DAIL_CAP:
        fee = DAIL_CAP
    return fee

def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if "" in code:
        return False
    return True
