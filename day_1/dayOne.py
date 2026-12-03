from collections import Counter

with open("numbers.txt") as f:
    counts = Counter(int(line) for line in f)

top_3 = counts.most_common(3)
ans_1, ans_2 = 1, 1

print("top3:\n")
for num, cnt in top_3:
    print(f"{num}:{cnt}\n")
    ans_1 *= num

bottom_3 = counts.most_common()[:-4:-1]

print("bottom 3:\n")
for num, cnt in bottom_3:
    print(f"{num}:{cnt}\n")
    ans_2 *= num
print(f"top 3 prod = {ans_1}\nbottom 3 prod: {ans_2}\n")

