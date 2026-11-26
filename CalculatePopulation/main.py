population = 10000
year = 10

for i in range(1,year + 1):
    pop_dec = (10/100) * population
    new_pop = population - pop_dec
    print("New Population:",int(new_pop))
    population = new_pop


