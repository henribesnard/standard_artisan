"""Test de fumée : le paquet core s'importe correctement."""


def test_import_core() -> None:
    import core

    assert core.__doc__ is not None
