from pyproj import Transformer
lat, lon = 7.084213, 4.803920

for epsg in ["EPSG:32631", "EPSG:32632", "EPSG:26332", "EPSG:26331", "EPSG:32630", "EPSG:26330"]:
    transformer = Transformer.from_crs("EPSG:4326", epsg, always_xy=True)
    x, y = transformer.transform(lon, lat)
    print(epsg, x, y)
