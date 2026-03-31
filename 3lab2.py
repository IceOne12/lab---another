from itertools import combinations, product

black_balls = range(5)
white_balls = range(10)

count_ways = 0

black_selections = combinations(black_balls, 3)

white_selections = combinations(white_balls, 4)

for chosen_blacks, chosen_whites in product(black_selections, white_selections):
    count_ways += 1

print(f"Количество способов выбрать 7 шаров (из них 3 черных): {count_ways}")
