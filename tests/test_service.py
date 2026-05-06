from service import unsafe_divide


def test_zero_denominator_is_controlled():
    try:
        unsafe_divide(1, 0)
    except ValueError as exc:
        assert 'zero' in str(exc).lower() or 'denominator' in str(exc).lower()
    else:
        raise AssertionError('zero denominator should be controlled')


def test_happy_path_divides():
    assert unsafe_divide(8, 2) == 4
