from app.pii.verhoeff import is_valid

def test_verhoeff():
    assert is_valid("2363")
    assert not is_valid("2364")
    
import pytest
from app.pii.recognizers import find

@pytest.mark.parametrize("text, expected", [
    ("bhai mera aadhar 1234 5678 9012 hai", ["AADHAAR"]),
    ("mera PAN abcde1234f hai", ["PAN"]),
    ("paise 9876543210@ybl pe bhej", ["UPI"]),
    ("call karo +91 98765 43210", ["PHONE"]),
    ("mail me at ravi@gmail.com", []),
    ("order id 1234 5678 9012", []),
])
def test_find(text, expected):
    assert [kind for _, _, kind in find(text)] == expected 
    
@pytest.mark.parametrize("text, expected", [
    ("My Aadhaar number is 1234 5678 9012.", ["AADHAAR"]),
    ("My PAN is ABCDE1234F.", ["PAN"]),
    ("Send the money to ravi@okaxis.", ["UPI"]),
    ("You can reach me on 9876543210.", ["PHONE"]),
    ("My order number is 1234 5678 9012.", []),
])
def test_find_english(text, expected):
    assert [kind for _, _, kind in find(text)] == expected 
    
from app.pii.masker import mask, unmask

def test_mask_and_unmask():
    text = "PAN ABCDE1234F and PQRSX6789K, again ABCDE1234F"
    masked, mapping = mask(text)
    assert masked == "PAN [PAN_1] and [PAN_2], again [PAN_1]"
    assert unmask(masked, mapping) == text          
    