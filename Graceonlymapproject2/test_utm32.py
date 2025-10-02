from pyproj import Transformer
transformer = Transformer.from_crs("EPSG:32632", "EPSG:4326", always_xy=True)
lon, lat = transformer.transform(287370.5113, 531601.5689)
print(lon, lat)
