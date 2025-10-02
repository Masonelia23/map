from pyproj import Transformer
lat = 4.806777
lon = 7.083999
for epsg in [32632, 32631, 32633]:
    transformer = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True)
    e, n = transformer.transform(lon, lat)
    print(epsg, e, n)
