"""Test de fumée : le paquet agent s'importe correctement."""


def test_import_agent() -> None:
    import agent

    assert agent.__doc__ is not None
