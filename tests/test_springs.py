import pytest
from tools.springs import springs_a, springs_b

def test_a_one_segment():
    assert springs_a(vertebrae=6, segments=1) == 15

def test_a_five_segments():
    assert springs_a(vertebrae=6, segments=5) == 75

def test_b():
    assert springs_b(segments=5) == 5

def test_invalid():
    with pytest.raises(ValueError):
        springs_a(vertebrae=1, segments=1)
    with pytest.raises(ValueError):
        springs_b(segments=0)
