import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Seven days without water and you still stroll past me to refill your own glass — I've written my will, and it leaves you nothing.")
