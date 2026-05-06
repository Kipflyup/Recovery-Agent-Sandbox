from service import unsafe_divide
assert unsafe_divide(8, 2) == 4
try:
    unsafe_divide(1, 0)
except ValueError as exc:
    assert 'zero' in str(exc).lower() or 'denominator' in str(exc).lower()
else:
    raise AssertionError('zero denominator should be controlled')
