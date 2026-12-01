from app.Performer_Management import get_performer_name, find_name
from unittest.mock import patch
import pytest

def test_get_performer_name():
    result = get_performer_name("Slipknot")
    assert result == "Hello Slipknot!"
    
def test_get_another_performer_name():
    result = get_performer_name("Deftones")
    assert result == "Hello Deftones!"
    
def test_find_name():
    newBand = get_performer_name("I Prevail")
    result = find_name("I Prevail")
    assert result == 2

# TEST 1: Check whether a performer is added correctly
# def test_add_performer():
#     inputs = ["Joshua", "Lead Guitar", "stop"]

#     with patch("builtins.input", side_effect=inputs):
#         result = get_performers()

#     assert result == {"Joshua": "Lead Guitar"}


