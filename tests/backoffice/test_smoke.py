"""Test de fumée : le paquet backoffice s'importe correctement."""


def test_import_backoffice() -> None:
    import backoffice

    assert backoffice.__doc__ is not None
