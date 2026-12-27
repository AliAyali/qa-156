FREE_HOUSE = 2
RATE = 6
DAIL_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_free(house):
    """ parking_free for parse house @inpute:house(number) 156 """
    if house <= FREE_HOUSE:
        return 0
    fee = RATE * (house - FREE_HOUSE)
    if fee > DAIL_CAP:
        fee = DAIL_CAP
    return fee

def is_valid_code(code):
    """ is_valid_code for verify code @inpute:code(number) 156 """
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if "" in code:
        return False
    return True