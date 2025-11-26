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


characters= [["a", 2], ["b", 3], ["c", 5], ["d", 7], ["e", 11], ["f", 13], ["g", 17],["h", 19], ["i", 23], ["j", 29], ["k", 31], ["l", 37], ["m", 41], ["n", 43],["o", 47], ["p", 53], ["q", 59], ["r", 61], ["s", 67], ["t", 71], ["u", 73],["v", 79], ["w", 83], ["x", 89], ["y", 97], ["z", 101],["0", 103], ["1", 107], ["2", 109], ["3", 113], ["4", 127], ["5", 131],["6", 137], ["7", 139], ["8", 149], ["9", 151],["!", 157], ['"', 163], ["#", 167], ["$", 173], ["%", 179], ["&", 181],["'", 191], ["(", 193], [")", 197], ["*", 199], ["+", 211], [",", 223],["-", 227], [".", 229], ["/", 233],[":", 239], [";", 241], ["<", 251], ["=", 257], [">", 263], ["?", 269],["@", 271],["[", 277], ["\\", 281], ["]", 283], ["^", 293], ["_", 307], ["`", 311],["{", 313], ["|", 317], ["}", 331], ["~", 337]]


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
    print("File Name: LinkedMethod3.py")
    print("Linked Method:")
    print("Name version")
    print(f"Spots wasted: {wasted}")
    print(f"Collisions: {collisions}")
    print(f"Time Taken: {end-start:0.2f} seconds")

def printStatsQuote():
    wasted = wastedSpots(hashTableQuote)
    print("File Name: LinkedMethod3.py")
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

