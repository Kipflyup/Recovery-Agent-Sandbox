def test_empty_list_is_controlled():
    from service import first_item
    try:
        first_item([])
    except ValueError as exc:
        assert 'empty' in str(exc).lower() or 'item' in str(exc).lower()
    else:
        raise AssertionError('empty list should be controlled')


def test_happy_path_returns_first_item():
    from service import first_item
    assert first_item(['a', 'b']) == 'a'
