import math

def perimeter(vertices):
    n = len(vertices)
    total = 0

    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        total += math.hypot(x2 - x1, y2 - y1)

    return total

polygon = [(0, 0), (4, 0), (4, 3), (0, 3)]

print(perimeter(polygon))

# (i + 1) % n wraps the last vertex back to vertex 0.
