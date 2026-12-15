from app.Performer_Management import get_saved_performers_as_dict, add_band, remove_band
from unittest.mock import patch
import pytest

# This test will most probably fail most of the time due to it viewing the ACTUAL csv which changes
def test_get_performers_as_dict():
    result = get_saved_performers_as_dict()
    assert result == {
        "Slipknot": "0123456789",
        "Deftones": "9876543210"
    }

def test_add_band():
    name = "Slipknot"
    contacts = "1234"
    result = add_band(name, contacts)
    assert result == {
        "Slipknot": "1234"
    }

def test_remove_band():
    name1, contact1 = "Slipknot", "1234"
    band1 = add_band(name1, contact1)
    name2, contact2 = "Deftones", "4321"
    band2 = add_band(name2, contact2)
    result = remove_band("Slipknot")
    assert result == {
        "Deftones": "4321"
    }
    

# TEST 1: Check whether a performer is added correctly
# def test_add_performer():
#     inputs = ["Joshua", "Lead Guitar", "stop"]

#     with patch("builtins.input", side_effect=inputs):
#         result = get_performers()

#     assert result == {"Joshua": "Lead Guitar"}


