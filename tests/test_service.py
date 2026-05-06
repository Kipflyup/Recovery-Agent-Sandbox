def test_missing_base_url_is_controlled():
    from service import build_url
    try:
        build_url({}, '/health')
    except ValueError as exc:
        assert 'base_url' in str(exc)
    else:
        raise AssertionError('missing base_url should be controlled')


def test_happy_path_builds_url():
    from service import build_url
    assert build_url({'base_url': 'https://example.com/'}, '/health') == 'https://example.com/health'
