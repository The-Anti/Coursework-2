from app.Performer_Management import get_performer_name
from unittest.mock import patch
import pytest

def test_get_performer_name():
    result = get_performer_name("Slipknot")
    assert result == "Hello Slipknot!"


# TEST 1: Check whether a performer is added correctly
# def test_add_performer():
#     inputs = ["Joshua", "Lead Guitar", "stop"]

#     with patch("builtins.input", side_effect=inputs):
#         result = get_performers()

#     assert result == {"Joshua": "Lead Guitar"}


