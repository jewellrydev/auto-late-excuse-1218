import os

# LateLine: one believable excuse, ready to text your boss.
LINE = "LateLine turns your worst morning into one believable excuse in 3 seconds, so you can text your boss before panic types for you. Pick your boss (strict, kind, or already suspicious), tap Generate, and get a one-line excuse plus a follow-up ready to send, like: 'My train stopped for a wedding party crossing the tracks; I have confetti in my shoes and a new godchild.' Save favorites, set a leave-by alarm, and never send 'traffic lol' again. Download LateLine and arrive late, but legendary."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
