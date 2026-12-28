import os

LINE = (
    "Simmer 500ml chicken stock, ginger, garlic, shiitake 10 min, whisk in "
    "2 tbsp miso, 1 tbsp soy, sesame oil, cook ramen noodles 2 min, top with "
    "a 6½-min egg, scallions, nori, smoking chilli-garlic oil."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
