from pyproj import Transformer
lat, lon = 7.083, 4.806
t = Transformer.from_crs("EPSG:4326", "EPSG:23232", always_xy=True)
print(t.transform(lon, lat))
