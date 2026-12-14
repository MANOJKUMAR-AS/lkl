
import json
import math


def create_hexagon(cx, cy, side):
    """Return six vertices of a flat-top hexagon."""

    vertices = []

    for i in range(6):
        angle = math.radians(60 * i)

        x = cx + side * math.cos(angle)
        y = cy + side * math.sin(angle)

        vertices.append((x, y))

    return vertices


# ==========================================
# 2. HONEYCOMB GRID
# ==========================================

def generate_honeycomb(xmin, ymin, xmax, ymax, side):

    dx = 1.5 * side
    dy = math.sqrt(3) * side

    centres = []

    cols = math.ceil((xmax - xmin) / dx) + 3
    rows = math.ceil((ymax - ymin) / dy) + 3

    for j in range(-2, cols):

        for k in range(-2, rows):

            cx = xmin + j * dx

            cy = ymin + (k + (j % 2) / 2) * dy

            centres.append((cx, cy))

    return centres


# ==========================================
# 3. POLYGON CLIPPING
# ==========================================

def clip_polygon(polygon, axis, bound, keep_greater):

    if not polygon:
        return []

    result = []

    def inside(p):

        value = p[axis]

        if keep_greater:
            return value >= bound - 1e-10

        return value <= bound + 1e-10

    def intersection(p1, p2):

        denominator = p2[axis] - p1[axis]

        if abs(denominator) < 1e-12:
            return p1

        t = (bound - p1[axis]) / denominator

        return (
            p1[0] + t * (p2[0] - p1[0]),
            p1[1] + t * (p2[1] - p1[1])
        )

    previous = polygon[-1]

    for current in polygon:

        prev_inside = inside(previous)
        curr_inside = inside(current)

        if curr_inside:

            if not prev_inside:
                result.append(intersection(previous, current))

            result.append(current)

        elif prev_inside:

            result.append(intersection(previous, current))

        previous = current

    return result


def intersection_area(hexagon, rectangle):

    x, y, w, h = rectangle

    polygon = hexagon

    polygon = clip_polygon(polygon, 0, x, True)
    polygon = clip_polygon(polygon, 0, x + w, False)

    polygon = clip_polygon(polygon, 1, y, True)
    polygon = clip_polygon(polygon, 1, y + h, False)

    if len(polygon) < 3:
        return 0.0

    area = 0.0

    for i in range(len(polygon)):

        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % len(polygon)]

        area += x1 * y2 - x2 * y1

    return abs(area) / 2


# ==========================================
# 4. SELECT INTERSECTING HEXAGONS
# ==========================================

def select_hexagons(rectangles, side):

    xmin = min(r[0] for r in rectangles)
    ymin = min(r[1] for r in rectangles)

    xmax = max(r[0] + r[2] for r in rectangles)
    ymax = max(r[1] + r[3] for r in rectangles)

    candidates = generate_honeycomb(
        xmin - 2 * side,
        ymin - 2 * side,
        xmax + 2 * side,
        ymax + 2 * side,
        side
    )

    selected = set()

    for rectangle in rectangles:

        for cx, cy in candidates:

            hexagon = create_hexagon(cx, cy, side)

            area = intersection_area(hexagon, rectangle)

            if area > 1e-10:

                selected.add((cx, cy))

    return sorted(selected)


# ==========================================
# 5. REMOVE REDUNDANT SHOTS
# ==========================================

def remove_duplicate_shots(shots):

    result = []

    seen = set()

    for cx, cy in shots:

        key = (round(cx, 9), round(cy, 9))

        if key not in seen:

            seen.add(key)
            result.append([cx, cy])

    return result


# ==========================================
# 6. PROCESS ONE TEST CASE
# ==========================================

def process_case(case):

    side = float(case["side"])

    if side <= 0:
        raise ValueError("Side must be positive")

    rectangles = case["care_areas"]

    if not rectangles:
        raise ValueError("No Care Areas supplied")

    for x, y, w, h in rectangles:

        if w <= 0 or h <= 0:
            raise ValueError("Invalid rectangle dimensions")

    shots = select_hexagons(rectangles, side)

    return remove_duplicate_shots(shots)


# ==========================================
# 7. MAIN
# ==========================================

def main():

    with open("input.json", "r") as f:
        data = json.load(f)

    results = []

    for index, case in enumerate(data):

        shots = process_case(case)

        print("Case:", index + 1)
        print("Number of shots:", len(shots))

        results.append(shots)

    with open("output.json", "w") as f:

        json.dump(results, f, indent=4)

    print("Output generated successfully!")


if __name__ == "__main__":
    main()
