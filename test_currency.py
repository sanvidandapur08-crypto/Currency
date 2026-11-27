
from currency import inr_to_usd, usd_to_inr

# Test INR to USD
def test_inr_to_usd():
    assert inr_to_usd(980) == 10

def test_inr_to_usd_2():
    assert inr_to_usd(1960) == 20

# Test USD to INR
def test_usd_to_inr():
    assert usd_to_inr(10) == 980

def test_usd_to_inr_2():
    assert usd_to_inr(20) == 1960
