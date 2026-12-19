def test_import():
    """
    This function allows the `titanic` package to be imported after installation.
    """
    
    import titanic
    assert titanic is not None
