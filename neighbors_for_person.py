import csv
import sys

from util import Node, StackFrontier, QueueFrontier

# Maps names to a set of corresponding person_ids
names = {}

# Maps person_ids to a dictionary of: name, birth, movies (a set of movie_ids)
people = {}

# Maps movie_ids to a dictionary of: title, year, stars (a set of person_ids)
movies = {}


def load_data(directory):
    """
    Load data from CSV files into memory.
    """
    # Load people
    with open(f"{directory}/people.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            people[row["id"]] = {
                "name": row["name"],
                "birth": row["birth"],
                "movies": set()
            }
            if row["name"].lower() not in names:
                names[row["name"].lower()] = {row["id"]}
            else:
                names[row["name"].lower()].add(row["id"])

    # Load movies
    with open(f"{directory}/movies.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    # Load stars
    with open(f"{directory}/stars.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])
            except KeyError:
                pass

def main():
    if len(sys.argv) > 2:
        sys.exit("Usage: python degrees.py [directory]")
    directory = sys.argv[1] if len(sys.argv) == 2 else "large"

    # Load data from files into memory
    print("Loading data...")
    load_data(directory)
    print("Data loaded.")

    source = person_id_for_name(input("Name: "))
    if source is None:
        sys.exit("Person not found.")
    target = person_id_for_name(input("Name: "))
    if target is None:
        sys.exit("Person not found.")

    path = shortest_path(source, target)

    if path is None:
        print("Not connected.")
    else:
        degrees = len(path)
        print(f"{degrees} degrees of separation.")
        path = [(None, source)] + path
        for i in range(degrees):
            person1 = people[path[i][1]]["name"]
            person2 = people[path[i + 1][1]]["name"]
            movie = movies[path[i + 1][0]]["title"]
            print(f"{i + 1}: {person1} and {person2} starred in {movie}")



def compare(person_id, target, explored):
    """
    Checks if a person_id is connected to the target.
    Returns a tuple where:
    - The first element is the target person_id if found.
    - The second element is the list of (movie_id, person_id) pairs excluding explored persons.
    """
    if person_id==target:
        a=[person_id,None]
        return(a)
    z=[]
    
    neighbors = neighbors_for_person(person_id, explored)
    for movie, actor in neighbors:      
        z.append(actor)
    return (None, z)  # Not found, return filtered neighbors


def shortest_path(source, target):
    """
    Returns the shortest list of (movie_id, person_id) pairs
    that connect the source to the target.

    If no possible path, returns None.
    """
    explored = set()
    explored.add(source)
    if source == target:
        return [(source)]
    
    array_counter = 1
    arrays = {}
    
    length = []
    path_found = False
    ch=[]
    for movie, actor in neighbors_for_person(source,explored):
        ch.append(actor)
    print(len(ch))
    while not path_found:
        
        if not ch:
            print("1.1")
            return None  # No more neighbors to explore
        print("array_counter=",array_counter)
        z = []
        j = 0
        for person_id in ch:
            
            l = "s" + str(array_counter) + "0" + str(j)
            name = f"c{l}"
            
            arrays[name] = []

            x = compare(person_id, target, explored)
            arrays[name].append(person_id)
            explored.add(person_id)
            z.extend(x[1])  # Add neighbors to the next set
            if x[0] is not None:
                
                path_found = True
                break
            j += 1   
        length.append(len(ch))
        ch = z  # Update ch for the next iteration
        if path_found:
            print("joy")
            break
        array_counter += 1
    way=[]
    for m,a in neighbors(person_id):
        if a==target:         
            temp=(m,a)
            way.append(temp)
            print("way=",way)
            break



    print(length)
    # Reconstruct the path
    if array_counter> 1:
        a = array_counter-1
    elif array_counter==1:
        for m,a in neighbors(source):
            if a == person_id:
                connection=(m,person_id)
                way=[(connection)]
                return way
    print(a)
    explored=[]

    p=person_id
    while a!=0:
        print(way)
        i=0
        while True:
            flag=False
            L = "s" + str(a) + "0" + str(i)
            name = f"c{L}"
            t=arrays[name][0]
            t=int(t)
            print("s",t)
            for m,actor in neighbors(t):
                print("hmmm")
                if actor==p:
                    flag==True
                    break
            i+=1
            if flag==True:
                break
        print("111")          
        connection=(m,actor)
        way.insert(0,connection)
        a -= 1
        p= arrays[name][0]
    print(way)
    return way  

def person_id_for_name(name):
    """
    Returns the IMDB id for a person's name,
    resolving ambiguities as needed.
    """
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]

def neighbors(person_id):
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person and are not in the explored set.
    """
    movie_ids = people[person_id]["movies"]
    neighbors = set()
    for movie_id in movie_ids:
        for neighbor_id in movies[movie_id]["stars"]:
            neighbors.add((movie_id, neighbor_id))
    return list(neighbors)

def neighbors_for_person(person_id, explored):
    print(person_id)
    if not(person_id):
        print("jolymoly")
        return None
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person and are not in the explored set.
    """
    
    # Retrieve the set of movies the person has starred in
    movie_ids = people.get(person_id, {}).get("movies", set())
    neighbors = set()
    print(movie_ids)
    
    # Iterate over each movie the person has starred in
    for movie_id in movie_ids:
        # Get all stars in the current movie
        for neighbor_id in movies[movie_id]["stars"]:
            # Ensure the neighbor is not in the explored set
            if neighbor_id not in explored:
                neighbors.add((movie_id, neighbor_id))
                
    return list(neighbors)

print(people)
explored=[]
f=neighbors_for_person(1297015,explored)
print(f)