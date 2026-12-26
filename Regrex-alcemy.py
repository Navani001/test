"""Detect broken strokes. Usage: python broken_strokes.py image.jpg [out.png]
pip install opencv-python numpy scikit-image
"""
import sys
import cv2
import numpy as np
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize

SCALE = 1          # raise to 2 for small text
GAP_FACTOR = 2.0   # max gap = GAP_FACTOR * stroke width
MAX_ANGLE = 40     # degrees an end may deviate from the gap direction
TRACE = 8          # pixels walked back to estimate direction


def page_mask(gray):
    """Keep only the white page, ignoring dark toolbars and borders."""
    _, th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    cs, _ = cv2.findContours(th, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    mask = np.zeros_like(gray)
    cv2.drawContours(mask, [cv2.convexHull(max(cs, key=cv2.contourArea))], -1, 255, -1)
    return cv2.erode(mask, np.ones((15, 15), np.uint8))


def deskew(img):
    """Rotate so that the table lines are horizontal."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150) & page_mask(gray)
    seg = cv2.HoughLinesP(edges, 1, np.pi / 720, 100,
                          minLineLength=gray.shape[1] // 5, maxLineGap=10)
    if seg is None:
        return img
    ang = [np.degrees(np.arctan2(y2 - y1, x2 - x1)) for x1, y1, x2, y2 in seg.reshape(-1, 4)]
    ang = [a for a in ang if abs(a) < 15]
    if not ang:
        return img
    h, w = gray.shape
    m = cv2.getRotationMatrix2D((w / 2, h / 2), float(np.median(ang)), 1)
    return cv2.warpAffine(img, m, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def remove_lines(bw):
    """Erase solid, dashed and dotted table lines."""
    joined = cv2.morphologyEx(bw, cv2.MORPH_CLOSE, np.ones((1, 25), np.uint8))
    joined = cv2.dilate(joined, np.ones((3, 1), np.uint8))
    h = cv2.morphologyEx(joined, cv2.MORPH_OPEN, np.ones((1, 221), np.uint8))
    h = cv2.dilate(h, np.ones((7, 1), np.uint8))
    return bw & ~h


def binarize(gray):
    gray = cv2.resize(gray, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_CUBIC)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    bw = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                               cv2.THRESH_BINARY_INV, 51, 15)
    bw &= page_mask(gray)
    bw = remove_lines(bw)
    # remove specks
    n, lab, stats, _ = cv2.connectedComponentsWithStats(bw)
    keep = stats[:, cv2.CC_STAT_AREA] >= 30
    keep &= stats[:, cv2.CC_STAT_HEIGHT] <= 90 * SCALE
    keep &= stats[:, cv2.CC_STAT_WIDTH] <= 200 * SCALE
    keep[0] = False
    return (keep[lab] * 255).astype(np.uint8)


def neighbours(skel, y, x):
    h, w = skel.shape
    return [(j, i) for j in range(max(y - 1, 0), min(y + 2, h))
            for i in range(max(x - 1, 0), min(x + 2, w))
            if (j, i) != (y, x) and skel[j, i]]


def direction(skel, end):
    """Unit vector pointing outwards from a stroke end."""
    path, seen = [end], {end}
    for _ in range(TRACE):
        nxt = [p for p in neighbours(skel, *path[-1]) if p not in seen]
        if not nxt:
            break
        seen.update(nxt)
        path.append(nxt[0])
    v = np.subtract(end, path[-1]).astype(float)
    return v / (np.linalg.norm(v) or 1)


def find_breaks(bw):
    skel = skeletonize(bw > 0)
    dist = cv2.distanceTransform(bw, cv2.DIST_L2, 5)
    if not skel.any():
        return []
    stroke = 2 * np.median(dist[skel])
    max_gap = GAP_FACTOR * stroke
    _, labels = cv2.connectedComponents(bw)

    ends = [(y, x) for y, x in zip(*map(np.ndarray.tolist, np.nonzero(skel)))
            if len(neighbours(skel, y, x)) == 1]
    dirs = [direction(skel, e) for e in ends]
    min_cos = np.cos(np.radians(MAX_ANGLE))

    if len(ends) < 2:
        return []
    candidates = []
    for a, b in cKDTree(ends).query_pairs(max_gap):
        gap = np.subtract(ends[b], ends[a]).astype(float)
        d = np.linalg.norm(gap)
        if d == 0 or d > max_gap:
            continue
        # only different pieces (breaks inside a closed loop are not covered)
        if labels[ends[a]] == labels[ends[b]]:
            continue
        u = gap / d
        if dirs[a] @ u >= min_cos and dirs[b] @ -u >= min_cos:
            candidates.append((d, a, b))

    used, breaks = set(), []
    for d, a, b in sorted(candidates):   # closest pairs first
        if a not in used and b not in used:
            used.update((a, b))
            breaks.append((ends[a], ends[b]))
    return breaks


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    img = cv2.imread(sys.argv[1])
    if img is None:
        sys.exit("Could not read image")
    img = deskew(img)
    bw = binarize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    breaks = find_breaks(bw)
    out = cv2.resize(img, None, fx=SCALE, fy=SCALE, interpolation=cv2.INTER_CUBIC)
    for (y1, x1), (y2, x2) in breaks:
        cv2.rectangle(out, (min(x1, x2) - 6, min(y1, y2) - 6),
                      (max(x1, x2) + 6, max(y1, y2) + 6), (0, 0, 255), 2)
    name = sys.argv[2] if len(sys.argv) > 2 else "breaks.png"
    cv2.imwrite(name, out)
    cv2.imwrite("binary.png", 255 - bw)
    print(f"{len(breaks)} possible breaks saved to {name}")


if __name__ == "__main__":
    main()
