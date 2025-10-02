import csv
import ezdxf
import statistics
from pyproj import Transformer

DXF_PATH = "GRACEONLY WATERS ESTATE_final submission.dxf"
CENTERS_CSV = "Graceonly waters plot points.csv"

centres = []
with open(CENTERS_CSV) as f:
    reader = csv.reader(f)
    for row in reader:
        if row and row[0].isdigit():
            north = float(row[1])
            east = float(row[2])
            centres.append((east, north))

centroid_e = statistics.mean(e for e, _ in centres)
centroid_n = statistics.mean(n for _, n in centres)
print('centroid local', centroid_e, centroid_n)

transformer = Transformer.from_crs("EPSG:32632", "EPSG:4326", always_xy=True)
lon, lat = transformer.transform(centroid_e, centroid_n)
print('centroid lat/lon', lat, lon)
