"""Test de fumée : le paquet web s'importe correctement."""


def test_import_web() -> None:
    import web

    assert web.__doc__ is not None
