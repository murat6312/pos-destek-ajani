def test_packages_import():
    import mock_tms
    import posagent

    assert posagent.__doc__ and mock_tms.__doc__
