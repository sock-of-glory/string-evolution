import random

CHARS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKMNOPQRSTUVWXYZ_0123456789., ([{}])|\\/?<>:;\'"`~!@#$%^&*-=+\t\n'

def find_fitness(a: str, b: str):
    return sum(1 for char_a, char_b in zip(a, b) if char_a == char_b)

def generate_starting_batch(l, a, c):
    for _ in range(a):
        s = ''
        for _ in range(c):
            s += random.choice(CHARS)
        l.append(s)

def breed_str(a, b):
    split = random.randint(1, len(a))
    return a[:split] + b[split:]

def generate_batch(base: str, count: int):
    result_list = []
    
    while len(result_list) < count:
        chars = list(base)
        
        num_mutations = 1
        indices_to_mutate = random.sample(range(len(base)), num_mutations)
        
        for idx in indices_to_mutate:
            new_char = random.choice(CHARS)
            while new_char == chars[idx]:
                new_char = random.choice(CHARS)
            chars[idx] = new_char
            
        new_string = "".join(chars)
        
        if new_string != base and new_string not in result_list:
            result_list.append(new_string)
            
    return result_list

strings = []
target = 'cheeseburger'
generate_starting_batch(strings, 100, len(target))

best_str = strings[0]
s_best_str = strings[1]
c = ''

best = -1
s_best = -1

gen = 0

while c != target:
    best = -1
    s_best = -1
    
    for i in strings:
        diff = find_fitness(target, i)

        if diff > best:
            s_best = best
            s_best_str = best_str
            best = diff
            best_str = i
        elif diff > s_best and i != best_str:
            s_best = diff
            s_best_str = i

    print(f'Generation: {gen}')
    print(f'Best: {best_str} ({best}/{len(target)})')
    print(f'2nd Best: {s_best_str} ({s_best}/{len(target)})\n')

    c = breed_str(best_str, s_best_str)
    print(f'Child: {c} ({find_fitness(target, c)}/{len(target)})\n')
    
    strings = generate_batch(c, 100)
    strings.append(best_str)
    strings.append(s_best_str)

    gen += 1
