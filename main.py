import os
LINE = "Santa's backup is Auntie Brenda: spare glowing nose in her handbag, and she calls Rudolph 'that boy'."
assert 1 <= len(LINE) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
