"""Test de fumée : le paquet bench s'importe correctement."""


def test_import_bench() -> None:
    import bench

    assert bench.__doc__ is not None
