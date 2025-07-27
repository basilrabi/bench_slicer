def classFactory(iface):  # pylint: disable=invalid-name
    from .bench_slicer import BenchSlicer
    return BenchSlicer(iface)

