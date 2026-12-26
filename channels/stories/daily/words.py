"""Numbers and clock times as spoken Telugu."""
from __future__ import annotations

ONES = ("సున్నా", "ఒకటి", "రెండు", "మూడు", "నాలుగు", "ఐదు", "ఆరు", "ఏడు", "ఎనిమిది", "తొమ్మిది", "పది", "పదకొండు",
        "పన్నెండు", "పదమూడు", "పద్నాలుగు", "పదిహేను", "పదహారు", "పదిహేడు", "పద్దెనిమిది", "పంతొమ్మిది")
TENS = {2: "ఇరవై", 3: "ముప్పై", 4: "నలభై", 5: "యాభై"}


def number(n: int) -> str:
    if n < 20:
        return ONES[n]
    return TENS[n // 10] + (f" {ONES[n % 10]}" if n % 10 else "")


def clock(minutes: int) -> str:
    """12-hour time of day, such as 'తొమ్మిది ముప్పై ఒకటి'; a full hour is 'మూడు గంటలు'"""
    h, m = (minutes // 60) % 12 or 12, minutes % 60
    if m:
        return f"{'ఒంటిగంట' if h == 1 else number(h)} {number(m)}"
    return "ఒంటిగంట" if h == 1 else f"{number(h)} గంటలు"
