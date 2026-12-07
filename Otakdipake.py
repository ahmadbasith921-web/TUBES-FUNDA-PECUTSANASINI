import cv2
import numpy as np

COLOR_CODES = {
    "Hitam":  (0, 1, None),
    "Cokelat": (1, 10, "±1%"),
    "Merah":  (2, 100, "±2%"),
    "Oranye": (3, 1_000, None),
    "Kuning": (4, 10_000, None),
    "Hijau":  (5, 100_000, "±0.5%"),
    "Biru":   (6, 1_000_000, "±0.25%"),
    "Ungu":   (7, 10_000_000, "±0.1%"),
    "Abu":    (8, 100_000_000, None),
    "Putih":  (9, 1_000_000_000, None),
    "Emas":   (None, 0.1, "±5%"),
    "Perak":  (None, 0.01, "±10%"),
}

HSV_RANGES = {
    "Hitam":   ([0, 0, 0], [180, 255, 50]),
    "Cokelat": ([5, 80, 40], [20, 255, 140]),
    "Merah":   ([0, 120, 70], [8, 255, 255]),
    "Oranye":  ([9, 130, 120], [18, 255, 255]),
    "Kuning":  ([20, 120, 120], [34, 255, 255]),
    "Hijau":   ([35, 70, 50], [85, 255, 255]),
    "Biru":    ([90, 80, 50], [130, 255, 255]),
    "Ungu":    ([131, 60, 50], [160, 255, 255]),
    "Emas":    ([18, 80, 110], [28, 200, 210]),
}

def format_ohm(value):
    if value >= 1_000_000:
        return f"{value / 1_000_000:.2f} MΩ"
    if value >= 1_000:
        return f"{value / 1_000:.2f} kΩ"
    return f"{value:.2f} Ω"

def detect_resistor_bands(bgr_crop):
    if bgr_crop is None or bgr_crop.size == 0:
        return None

    h, w, _ = bgr_crop.shape
    if h > w:
        bgr_crop = cv2.rotate(bgr_crop, cv2.ROTATE_90_COUNTERCLOCKWISE)
        h, w, _ = bgr_crop.shape

    # Ambil bagian tengah horizontal badan resistor
    strip = bgr_crop[int(h * 0.35):int(h * 0.65), int(w * 0.15):int(w * 0.85)]
    hsv = cv2.cvtColor(strip, cv2.COLOR_BGR2HSV)

    detected = []
    for color_name, (lower, upper) in HSV_RANGES.items():
        mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            if cv2.contourArea(cnt) > (strip.shape[0] * strip.shape[1] * 0.02):
                x, _, _, _ = cv2.boundingRect(cnt)
                detected.append((x, color_name))

    # Urutkan gelang dari kiri ke kanan
    detected.sort(key=lambda item: item[0])
    bands = []
    for _, name in detected:
        if not bands or bands[-1] != name:
            bands.append(name)

    if len(bands) < 3:
        return {"bands": bands, "value": "Gelang kurang jelas, coba foto lebih dekat"}

    d1 = COLOR_CODES.get(bands[0], (None,))[0]
    d2 = COLOR_CODES.get(bands[1], (None,))[0]
    mult = COLOR_CODES.get(bands[2], (None, None))[1]
    tol = COLOR_CODES.get(bands[3], (None, None, "±5%"))[2] if len(bands) >= 4 else "±5%"

    if d1 is None or d2 is None or mult is None:
        return {"bands": bands, "value": "Urutan warna tidak valid"}

    resistance = (d1 * 10 + d2) * mult
    return {
        "bands": bands[:4],
        "value": f"{format_ohm(resistance)} {tol or ''}".strip()
    }
