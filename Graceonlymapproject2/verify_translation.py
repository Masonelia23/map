import csv
from pyproj import Transformer

OFFSET_E = 167700
OFFSET_N = 495900

transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)

points = [
    (4.803920, 7.084213),
    (4.806364, 7.084213),
    (4.803920, 7.081783),
]
for lon, lat in points:
    e, n = transformer.transform(lon, lat)
    print('utm', e, n, 'local approx', e - OFFSET_E, n - OFFSET_N)
