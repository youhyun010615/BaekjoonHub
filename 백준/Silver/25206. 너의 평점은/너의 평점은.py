# 전공 평점 = (학점 * 과목평점)의 합 % 학점의 합

grade = {
  "A+": 4.5,
  "A0": 4.0,
  "B+": 3.5,
  "B0": 3.0,
  "C+": 2.5,
  "C0": 2.0,
  "D+": 1.5,
  "D0": 1.0,
  "F": 0.0,
}

total = 0
credit = 0

for _ in range(20):
  name, c, g = input().split()
  c = float(c)
  if g == "P":
    continue
  total += c * grade.get(g)
  credit += c

print(total / credit)