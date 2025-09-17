import random

V = 5
# set to range of sounds to include in outputs
C = 10
# set to desired min and max word length
MIN_L, MAX_L = 5, 9
# set to # of chars to add to pull list
CHAR_COUNT = 3

vowels = ['a', 'i', 'u', 'e', 'o']
chars = ['v', 'k', 's', 't', 'n', 'h', 'm', 'y', 'r', 'w']

filled = []
for i in range(CHAR_COUNT):
    for x in range(V):
        filled.append(vowels[x])
    for x in range(1, C):
        for j in range(V):
            filled.append(chars[x] + vowels[j])

quit = False

while filled and not quit:
    # get word length
    length = random.randint(MIN_L, MAX_L)
    if length > len(filled):
        length = len(filled)

    cur = ""
    for x in range(length):
        rand_char = random.randint(0, len(filled) - 1)
        cur += filled[rand_char] + " "
        del filled[rand_char]
    print(cur)
    if len(filled) == 1:
        break
    i = input('type q to quit, enter for another word: ')
    if i == 'q':
        quit = True
