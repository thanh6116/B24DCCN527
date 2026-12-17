from math import sin, cos, asin, sqrt

lon1, lat1 = map(float, input().split())
lon2, lat2 = map(float, input().split())

# Cách này khớp output mẫu của tài liệu D19.
R = 6371
a = (sin((lat2 - lat1) / 2) ** 2
     + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2)
a = max(0.0, min(1.0, a))
d = 2 * R * asin(sqrt(a))
print(f'{d:.2f}')
