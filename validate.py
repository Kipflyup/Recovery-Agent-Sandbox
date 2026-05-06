from service import first_item
assert first_item(['a', 'b']) == 'a'
try:
    first_item([])
except ValueError as exc:
    assert 'empty' in str(exc).lower() or 'item' in str(exc).lower()
else:
    raise AssertionError('empty list should be controlled')
