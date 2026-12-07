import os

LINE = (
    "4 a.m. on Mount Bromo's crater rim: sweet kopi warming your hands, "
    "the sky turning pink above a breathing volcano. By breakfast you're "
    "eating nasi pecel off a banana leaf for one dollar. Indonesia is "
    "closer than you think. Book the flight."
)

assert 1 <= len(LINE) <= 280

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
