import math

def cover_rectangle_with_flat_top_hexagons(rect, s):

    rx, ry, rw, rh = rect
    rx_max, ry_max = rx + rw, ry + rh

    dx = 1.5 * s
    dy = math.sqrt(3) * s

    centers = []
    col = 0
    while True:
        cx = rx + col * dx
        if cx - s > rx_max:
            break
        y_start = ry + (0.5 * dy if col % 2 == 1 else 0.0)
        if col % 2 == 1:
            y_start -= dy

        row = 0
        while True:
            cy = y_start + row * dy
            if cy - dy / 2 > ry_max:
                break

            if hex_intersects_rect(cx, cy, s, rx, ry, rx_max, ry_max):
                centers.append((cx, cy))
            row += 1
        col += 1

    return centers


def hex_intersects_rect(cx, cy, s, rx_min, ry_min, rx_max, ry_max):
 
    half_h = (math.sqrt(3) / 2) * s
    if (
        cx + s < rx_min
        or cx - s > rx_max
        or cy + half_h < ry_min
        or cy - half_h > ry_max
    ):
        return False


    if rx_min <= cx <= rx_max and ry_min <= cy <= ry_max:
        return True

    closest_x = max(rx_min, min(cx, rx_max))
    closest_y = max(ry_min, min(cy, ry_max))
    px = abs(closest_x - cx)
    py = abs(closest_y - cy)

    return (py <= half_h + 1e-9) and (
        math.sqrt(3) * px + py <= math.sqrt(3) * s + 1e-9
    )


rectangle = [29,0,16,20]  
side_length = 10
hex_centers = cover_rectangle_with_flat_top_hexagons(rectangle, side_length)
print(f"Total hexagons used: {len(hex_centers)}")
for center in hex_centers[:5]:
    print(f"({center[0]:.2f}, {center[1]:.2f})")
