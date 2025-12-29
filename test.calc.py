import pytest

# Правильный тест
def test_add():
    from calc import add
    assert add(2, 3) == 5

# Еще один правильный тест  
def test_multiply():
    from calc import multiply
    assert multiply(2, 3) == 6

# Тест который УПАДЕТ - специально!
def test_failing_test():
    """Этот тест специально написан с ошибкой"""
    assert 1 + 1 == 3  # Неправильно! 1+1=2, а не 3
