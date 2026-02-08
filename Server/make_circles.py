import random
import numpy as np
from PIL import Image

SIZE = 64

def save_gray(img: np.ndarray, path: str) -> None:
    Image.fromarray(img.astype(np.uint8)).save(path)

def draw_line(img: np.ndarray, x0: int, y0: int, x1: int, y1: int, val: int = 255) -> None:
    """Bresenham line on a uint8 2D image."""
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    x, y = x0, y0

    while True:
        if 0 <= x < img.shape[1] and 0 <= y < img.shape[0]:
            img[y, x] = val
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x += sx
        if e2 <= dx:
            err += dx
            y += sy

def fill_triangle(img: np.ndarray, p0, p1, p2, val: int = 255) -> None:
    """Fill a triangle using barycentric coordinates."""
    x0, y0 = p0
    x1, y1 = p1
    x2, y2 = p2

    min_x = max(min(x0, x1, x2), 0)
    max_x = min(max(x0, x1, x2), img.shape[1] - 1)
    min_y = max(min(y0, y1, y2), 0)
    max_y = min(max(y0, y1, y2), img.shape[0] - 1)

    def edge(ax, ay, bx, by, cx, cy):
        return (cx - ax) * (by - ay) - (cy - ay) * (bx - ax)

    area = edge(x0, y0, x1, y1, x2, y2)
    if area == 0:
        return

    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            w0 = edge(x1, y1, x2, y2, x, y)
            w1 = edge(x2, y2, x0, y0, x, y)
            w2 = edge(x0, y0, x1, y1, x, y)

            # Accept either winding
            if (w0 >= 0 and w1 >= 0 and w2 >= 0) or (w0 <= 0 and w1 <= 0 and w2 <= 0):
                img[y, x] = val

def make_triangle_image() -> np.ndarray:
    img = np.zeros((SIZE, SIZE), dtype=np.uint8)
    # A simple centered triangle
    p0 = (SIZE // 2, 25)      # top
    p1 = (24, SIZE - 24)      # bottom-left
    p2 = (SIZE - 24, SIZE - 24)  # bottom-right
    fill_triangle(img, p0, p1, p2, 255)
    return img

def make_stick_figure_image() -> np.ndarray:
    img = np.zeros((SIZE, SIZE), dtype=np.uint8)

    cx = SIZE // 2
    head_r = 8
    head_cy = 16

    # Head (simple circle outline)
    for y in range(SIZE):
        for x in range(SIZE):
            d2 = (x - cx) ** 2 + (y - head_cy) ** 2
            if (head_r - 1) ** 2 <= d2 <= head_r ** 2:
                img[y, x] = 255

    # Body
    draw_line(img, cx, head_cy + head_r, cx, 44, 255)

    # Arms
    draw_line(img, cx, 28, cx - 14, 34, 255)
    draw_line(img, cx, 28, cx + 14, 34, 255)

    # Legs
    draw_line(img, cx, 44, cx - 12, 58, 255)
    draw_line(img, cx, 44, cx + 12, 58, 255)

    return img

def make_random_lines_image(seed: int | None = None) -> np.ndarray:
    if seed is not None:
        random.seed(seed)
    img = np.zeros((SIZE, SIZE), dtype=np.uint8)

    for _ in range(3):
        x0 = random.randint(0, SIZE - 1)
        y0 = random.randint(0, SIZE - 1)
        x1 = random.randint(0, SIZE - 1)
        y1 = random.randint(0, SIZE - 1)
        draw_line(img, x0, y0, x1, y1, 255)

    return img

if __name__ == "__main__":
    triangle = make_triangle_image()
    stick = make_stick_figure_image()
    lines = make_random_lines_image(seed=123)  # change/remove seed for different lines each run

    save_gray(triangle, "triangle_64.png")
    save_gray(stick, "stick_figure_64.png")
    save_gray(lines, "random_3_lines_64.png")

    print("Saved: triangle_64.png, stick_figure_64.png, random_3_lines_64.png")
