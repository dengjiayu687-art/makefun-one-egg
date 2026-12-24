import os
ENTRY = "Crack one egg onto sizzling grated cheese so the edges fry lacy-crisp while the yolk stays runny, then fold it over chili-honey toast: crunchy, molten, sweet heat in every bite."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
