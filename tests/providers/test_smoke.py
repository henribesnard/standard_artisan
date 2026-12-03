"""Test de fumée : le paquet providers s'importe correctement."""


def test_import_providers() -> None:
    import providers

    assert providers.__doc__ is not None
