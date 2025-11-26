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

class MovieReview:

    def __init__(self, value):
        self.movie_title = value[0]
        self.genre = value[1]
        self.date = value[2]
        self.director = value[3]
        self.revenue = value[4]
        self.rating = value[5]
        self.duranation = value[6]
        self.company = value[7]
        self.quote = value[8]
        self.next = None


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
    num = 0
    # for each letter word
    for i in word:
        # check each number associated with a number in the char list
        for j in chars:
            # if i matches the letter add the number value to the total
            if i == j[0]:
                num += j[1]

    return num

def insertLinked(movie, table):
    # set the key i got from the name
    key = hash_num(movie.movie_title,characters)
    # to prevent it from going outside of the range
    i = key % size      
    # tracks collisions
    collisions = 0
    # if the spot is taken go next and add 1 to collisions and add the movie to the end of that index
    if table[i] != None: 
        collisions+=1
        current = table[i]
        while(current.next != None):
            current = current.next
        current.next = movie
        
    #set the index thats open to the movie
    else:
        table[i] = movie

    return collisions

def insertLinkedQuote(movie, table):
    # set the key i got from the name
    key = hash_num(movie.quote,characters)
    # to prevent it from going outside of the range
    i = key % size      
    # tracks collisions
    collisions = 0
    # if the spot is taken go next and add 1 to collisions and add the movie to the end of that index
    if table[i] != None: 
        collisions+=1
        current = table[i]
        while(current.next != None):
            current = current.next
        current.next = movie
    #set the index thats open to the movie
    else:
        table[i] = movie
        print(table[i],movie)

    return collisions

# Count the wasted spots
def wastedSpots(table):
    wastedSpots = 0
    # for each empty spot in the hashtable add 1
    for i in table:
        if i == None:
            wastedSpots+=1
    return wastedSpots

# print all the stats
def printStatsName():
    wasted = wastedSpots(hashTableName)
    print("File Name: LinkedMethod2.py")
    print("Linked Method:")
    print("Name version")
    print(f"Spots wasted: {wasted}")
    print(f"Collisions: {collisions}")
    print(f"Time Taken: {end-start:0.2f} seconds")

def printStatsQuote():
    wasted = wastedSpots(hashTableQuote)
    print("File Name: LinkedMethod2.py")
    print("Linked Method:")
    print("Quote version")
    print(f"Spots wasted: {wasted}")
    print(f"Collisions: {collisions}")
    print(f"Time Taken: {end-start:0.2f} seconds\n")

start = time.time()

collisions = 0

for movie in movies:
    # catch the temp variable to add the collisions up each time a movie is added
    data = MovieReview(movie)
    temp = insertLinked(data, hashTableName)
    collisions = collisions + temp

end = time.time()
printStatsName()

start = time.time()

collisions = 0

for movie in movies:
    # catch the temp variable to add the collisions up each time a movie is added
    data = MovieReview(movie)
    temp = insertLinkedQuote(data, hashTableQuote)
    collisions = collisions + temp

end = time.time()
printStatsQuote()

