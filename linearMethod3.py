import csv
import time
    # linear method
    # make a key based off of string make consistent
    # if collision go next in list until you find an open spot

    # linkedlist method
    # make a key based off of string make consistent
    # if collision append

    # prime numbers method
    # I dont know yet

def hashFunction(stringData): 
    pass

characters= [["a", 0], ["b", 1], ["c", 2], ["d", 3], ["e", 4], ["f", 5], ["g", 6],["h", 7], ["i", 8], ["j", 9], ["k", 10], ["l", 11], ["m", 12], ["n", 13],["o", 14], ["p", 15], ["q", 16], ["r", 17], ["s", 18], ["t", 19], ["u", 20],["v", 21], ["w", 22], ["x", 23], ["y", 24], ["z", 25],["0", 26], ["1", 27], ["2", 28], ["3", 29], ["4", 30], ["5", 31],["6", 32], ["7", 33], ["8", 34], ["9", 35],["!", 36], ['"', 37], ["#", 38], ["$", 39], ["%", 40], ["&", 41],["'", 42], ["(", 43], [")", 44], ["*", 45], ["+", 46], [",", 47],["-", 48], [".", 49], ["/", 50],[":", 51], [";", 52], ["<", 53], ["=", 54], [">", 55], ["?", 56],["@", 57],["[", 58], ["\\", 59], ["]", 60], ["^", 61], ["_", 62], ["`", 63],["{", 64], ["|", 65], ["}", 66], ["~", 67]]


size = 15000
hashTableName = [None] * size
hashTableQuote = [None] * size


file = "MOCK_DATA.csv"
counter = 0

movies = []

with open(file,'r', newline='', encoding="utf8") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        if counter == 0:
            counter+=1
            continue
        print(row)
        # create a Dataitem from row (movie = DataItem(row))
        # feed the appropriate field into the hash function
        #   to get key
        # mod the key value by the hash table length
        # try to insert DataItem into the hash table
        # handle any collisions
        movies.append(row)
        counter+=1

print(counter)

def hash_num(word,chars):
    num = 1
    # for each letter word
    for i in word:
        # check each number associated with a number in the char list
        for j in chars:
            # if i matches the letter add the number value to the total
            if i == j[0]:
                num = num * j[1]

    return num

# def hash_list(movies,chars):
#     numList = []
#     # for each movie in movies
#     for i in movies:
#         # find the value for the name
#         num = hash_num(i[0],chars)
#         # append the value to the list
#         numList.append(num)
#     return numList


# numList = hash_list(movies,characters)

# print(numList)


def insertLinear(movie, table):
    # set the key i got from the name
    key = hash_num(movie[0],characters)
    # to prevent it from going outside of the range
    i = key % size      
    # tracks collisions
    collisions = 0
    # if the spot is taken go next and add 1 to collisions
    while table[i] != None: 
        i = (i + 1) % size
        collisions+=1

    #set the index thats open to the movie
    table[i] = movie

    return collisions

def insertLinearQuote(movie, table):
    # set the key i got from the name
    key = hash_num(movie[8],characters)
    # to prevent it from going outside of the range
    i = key % size      
    # tracks collisions
    collisions = 0
    # if the spot is taken go next and add 1 to collisions
    while table[i] != None: 
        i = (i + 1) % size
        collisions+=1

    #set the index thats open to the movie
    table[i] = movie

    return collisions

# Count the wasted spots
def wastedSpots():
    wastedSpots = 0
    # for each empty spot in the hashtable add 1
    for i in hashTableName:
        if i == None:
            wastedSpots+=1
    return wastedSpots

# print all the stats
def printStatsName():
    wasted = wastedSpots()
    print("File Name: LinearMethod3.py")
    print("Linear Method:")
    print("Name version")
    print(f"Spots wasted: {wasted}")
    print(f"Collisions: {collisions}")
    print(f"Time Taken: {end-start:0.2f} seconds")

def printStatsQuote():
    wasted = wastedSpots()
    print("File Name: LinearMethod3.py")
    print("Linear Method:")
    print("Quote version")
    print(f"Spots wasted: {wasted}")
    print(f"Collisions: {collisions}")
    print(f"Time Taken: {end-start:0.2f} seconds\n")

start = time.time()

collisions = 0

for movie in movies:
    # catch the temp variable to add the collisions up each time a movie is added
    temp = insertLinear(movie, hashTableName)
    collisions = collisions + temp

end = time.time()
printStatsName()

start = time.time()

collisions = 0

for movie in movies:
    # catch the temp variable to add the collisions up each time a movie is added
    temp = insertLinearQuote(movie, hashTableQuote)
    collisions = collisions + temp

end = time.time()
printStatsQuote()
