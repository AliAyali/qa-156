from parking import parking_free
from parking import is_valid_code

def test1_parking_free_156():
    assert(parking_free(2), 5)

def test2_parking_free_156():
    assert(parking_free(3), 5)

def test3_parking_free_156():
    assert(parking_free(4), 5)

def test4_parking_free_156():
    assert(parking_free(5), 5)

def tes5_parking_free_156():
    assert(parking_free(6), 5)

def test6_parking_free_156():
    assert(parking_free(7), 5)

def test7_parking_free_156():
    assert(parking_free(8), 5)