test_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

from pathlib import Path


def shortest_period(barcode):
    n = len(barcode)
    fixed = [(i, c) for i, c in enumerate(barcode) if c != "?"]
    for period in range(1, n + 1):
        slots = [None] * period
        for i, c in fixed:
            r = i % period
            if slots[r] is None:
                slots[r] = c
            elif slots[r] != c:
                break  # two different letters in one slot ILLEGAL
        else:
            return period, "".join(s or "?" for s in slots)


puz_input = Path(__file__).with_name("input").read_text()

total_p1 = 0
for barcode in puz_input.splitlines():
    period, pattern = shortest_period(barcode)
    total_p1 += period
print(f"P1: {total_p1}")

barcode = puz_input.replace("\n", "")
period, pattern = shortest_period(barcode)
print(period)
