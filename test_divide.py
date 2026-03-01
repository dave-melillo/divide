#!/usr/bin/env python3
"""
test_divide.py - Test suite for divide.py
"""

import pytest
from divide import divide


def test_basic_division():
    """Test basic division operations"""
    assert divide(10, 2) == 5.0
    assert divide(9, 3) == 3.0
    assert divide(1, 2) == 0.5


def test_negative_numbers():
    """Test division with negative numbers"""
    assert divide(-10, 2) == -5.0
    assert divide(10, -2) == -5.0
    assert divide(-10, -2) == 5.0


def test_float_division():
    """Test division with floats"""
    assert divide(7.5, 2.5) == 3.0
    assert divide(1.0, 3.0) == pytest.approx(0.333333, rel=1e-5)


def test_zero_division():
    """Test that dividing by zero raises ZeroDivisionError"""
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


def test_type_errors():
    """Test that invalid types raise TypeError"""
    with pytest.raises(TypeError):
        divide("10", 2)
    
    with pytest.raises(TypeError):
        divide(10, "2")
    
    with pytest.raises(TypeError):
        divide(None, 5)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
