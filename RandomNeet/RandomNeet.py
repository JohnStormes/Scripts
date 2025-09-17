import random

# change boolean values as desired
ARRAYS_AND_HASHING =            (True, "arrays & hashing")
TWO_POINTERS =                  (True, "two pointers")
SLIDING_WINDOW =                (True, "sliding window")
STACK =                         (True, "stack")
BINARY_SEARCH =                 (True, "binary search")
LINKED_LIST =                   (True, "linked list")
TREES =                         (True, "trees")
HEAP_PRIORITY_QUEUE =           (False, "heap/priority queue")
BACKTRACKING =                  (True, "backtracking")
TRIES =                         (True, "tries")
GRAPHS =                        (True, "graphs")
ADVANCED_GRAPHS =               (False, "advanced graphs")
ONE_D_DYNAMIC_PROGRAMMING =     (False, "1-d dynamic programming")
TWO_D_DYNAMIC_PROGRAMMING =     (False, "2-d dynamic programming")
GREEDY =                        (True, "greedy")
INTERVALS =                     (True, "intervals")
MATH_AND_GEOMETRY =             (True, "math & geometry")
BIT_MANIPULATION =              (True, "bit manipulation")

allSections = [
    ARRAYS_AND_HASHING,
    TWO_POINTERS,
    SLIDING_WINDOW,
    STACK,
    BINARY_SEARCH,
    LINKED_LIST,
    TREES,
    HEAP_PRIORITY_QUEUE,
    BACKTRACKING,
    TRIES,
    GRAPHS,
    ADVANCED_GRAPHS,
    ONE_D_DYNAMIC_PROGRAMMING,
    TWO_D_DYNAMIC_PROGRAMMING,
    GREEDY,
    INTERVALS,
    MATH_AND_GEOMETRY,
    BIT_MANIPULATION
]

filepath = "NeetLinks.txt"
sections = []
for section in allSections:
    if section[0]:
        sections.append(section)

try:
    # Open the file in read mode ('r') using a 'with' statement
    with open(filepath, 'r') as file:
        lines = file.readlines()
        while True:
            user = input("press q to quit, enter for another link\n")
            if user == 'q':
                break
            rand = random.randint(0, len(sections) - 1)
            secName = sections[rand][1]
            for i, line in enumerate(lines):
                if line.strip() == secName:
                    numLinks = int(lines[i + 1])
                    randLink = random.randint(1, numLinks)

                    print(lines[i + 1 + randLink])
                    break

except FileNotFoundError:
    print(f"Error: The file '{filepath}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
