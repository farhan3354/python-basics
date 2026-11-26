scores=(12,234,45,12,345,23)
scoreschange=(128,24,59,29,35,239)

print(scores[1])
print(len(scores))

for score in scores:
    print(score)

print(scores.count(12))

print(scores.index(12))

new_scores=scores+(23,45,67)
print(new_scores)

changes=list(new_scores)
changes[0]=100
print(changes)

chagneset= set(changes)
print(chagneset)

changedic =dict(zip(changes, scoreschange))
print(changedic)