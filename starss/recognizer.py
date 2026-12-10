# recognizer.py
import math

def normalize(points):
    cx = sum(x for x, y in points) / len(points)
    cy = sum(y for x, y in points) / len(points)
    shifted = [(x - cx, y - cy) for x, y in points]
    size = max(max(abs(x), abs(y)) for x, y in shifted) or 1
    return [(x / size, y / size) for x, y in shifted]

def one_side(a, b):
    return sum(min(math.dist(p, q) for q in b) for p in a) / len(a)

def distance(a, b):
    return (one_side(a, b) + one_side(b, a)) / 2

def recognize(drawn_points, constellations):
    drawn = normalize(drawn_points)
    results = []
    for name, info in constellations.items():
        template = normalize(info["stars"])
        results.append((name, distance(drawn, template)))
    results.sort(key=lambda item: item[1])
    return results