import os

LINE = (
    "Mix 200g flour to 300ml buttermilk (2:3), 2tsp baking powder, "
    "½tsp soda, 1tbsp sugar, pinch salt, 1 egg, 40g nutty brown butter; "
    "rest 10 min, fry 60ml at 180°C till bubbles pop open, flip once, 1 min."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
