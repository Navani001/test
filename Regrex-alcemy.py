"""Find regions with broken letters (no OCR, no training).
Usage: python detect_broken_text.py page1.jpg page2.jpg ...
"""
import sys
import cv2
import numpy as np

MAD_K = 3.0          # how unusual a tile must be compared with the page
MIN_SCORES = 2       # number of scores that must be unusual
# absolute floors: values below these are never called unusual
FLOORS = {"fragments": 0.15, "gap": 0.10, "holes": 0.15, "ragged": 0.20}


def binarize(gray):
    gray = cv2.medianBlur(gray, 3)
    ink = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY_INV, 41, 12)
    return ink


def components(mask):
    n, _, stats, cent = cv2.connectedComponentsWithStats(mask, 8)
    return stats[1:], cent[1:]


def letter_height(stats):
    h = stats[:, cv2.CC_STAT_HEIGHT]
    h = h[(h > 12) & (h < 200)]
    return float(np.median(h)) if len(h) else 30.0


def tile_scores(tile, H):
    stats, _ = components(tile)
    if len(stats) < 4:
        return None
    ink = max(int((tile > 0).sum()), 1)

    # 1. fragments: share of very short blobs
    frag = np.mean(stats[:, cv2.CC_STAT_HEIGHT] < 0.3 * H)

    # 2. gap closing: how many blobs merge after a small closing
    closed = cv2.morphologyEx(tile, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    gap = max(0, len(stats) - len(components(closed)[0])) / len(stats)

    # 3. tiny enclosed holes (natural holes are larger)
    contours, hier = cv2.findContours(tile, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    tiny = 0
    if hier is not None:
        for c, info in zip(contours, hier[0]):
            if info[3] >= 0 and cv2.contourArea(c) < 0.01 * H * H:
                tiny += 1
    holes = tiny / len(stats)

    # 4. raggedness: boundary pixels per ink pixel
    edge = cv2.morphologyEx(tile, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    ragged = int(((edge > 0) & (tile > 0)).sum()) / ink

    return {"fragments": float(frag), "gap": float(gap),
            "holes": float(holes), "ragged": float(ragged)}


def analyse(path):
    img = cv2.imread(path)
    if img is None:
        raise SystemExit(f"Cannot read {path}")
    scale = 2000 / img.shape[1]
    img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ink = binarize(gray)

    stats, _ = components(ink)
    H = letter_height(stats)
    th, tw = int(3 * H), int(6 * H)

    tiles = []
    for y in range(0, max(1, ink.shape[0] - th + 1), th // 2):
        for x in range(0, max(1, ink.shape[1] - tw + 1), tw // 2):
            tile = ink[y:y + th, x:x + tw]
            if not 0.02 < (tile > 0).mean() < 0.75:   # skip blank or solid areas
                continue
            # skip near-black areas such as toolbars: only sensor noise there
            if np.percentile(gray[y:y + th, x:x + tw], 75) < 60:
                continue
            # skip low-contrast areas: screen grain, not text
            lo, hi = np.percentile(gray[y:y + th, x:x + tw], [2, 98])
            if hi - lo < 60:
                continue
            s = tile_scores(tile, H)
            if s:
                tiles.append(((x, y, tw, th), s))

    if not tiles:
        return img, []

    limits = {}
    for key in FLOORS:
        v = np.array([s[key] for _, s in tiles])
        med = np.median(v)
        mad = np.median(np.abs(v - med))
        limits[key] = max(FLOORS[key], med + MAD_K * mad)

    bad = []
    for box, s in tiles:
        over = [k for k in FLOORS if s[k] > limits[k]]
        if len(over) >= MIN_SCORES:
            bad.append((box, over))
    return img, bad


if __name__ == "__main__":
    for path in sys.argv[1:]:
        img, bad = analyse(path)
        for (x, y, w, h), _ in bad:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
        out = path.rsplit(".", 1)[0] + "_checked.jpg"
        cv2.imwrite(out, img)
        print(f"{path}: {'FLAGGED' if bad else 'ok'} ({len(bad)} tiles) -> {out}")
