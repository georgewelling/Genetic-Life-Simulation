import csv
import sqlite3
from sqlite3 import Error
import time
            
myFile = open("test.csv", "r")
csvFile = list(csv.reader(myFile, delimiter=",")) 
#splits up the csv file at the , separating the pieces of data
myFile.close()

dbFile = "new2.db"
class Database():
    def strippingLists(char, old): 
        #this recursive program strips the excess characters (old) out of the lists to make the data more legible.
        if char == '':
            return ''
        if char[0] in old:
            return Database.strippingLists(char[1:], old)
        return char[0] + Database.strippingLists(char[1:], old)

    

    def createConnection(dbFile): 
        #creates a connection to the database passed in to the function
        conn = None
        try: 
            conn = sqlite3.connect(dbFile)
            print(sqlite3.version) 
            #checks we are using the correct version of sqlite (2.6.0 at the time of creation) 
        except Error as e:
            print(e)
        try: 
            c = conn.cursor()
        except Error as e:
            print(e)
        return conn

    def createTable(conn, createTableSQL): 
        #a generic function that I will use to pass SQL into the function that creates tables in a database
        try:
            c = conn.cursor()
            c.execute(createTableSQL)
            conn.commit()
        except Error as e:
            print(e)

    def createSyndrome(conn): 
        #this function will input hard-coded data into the table Syndrome.
        sql = '''INSERT INTO Syndrome(SyndromeName,Description,Chance)
        VALUES("Down Syndrome", "Trisomy 21", "0.14%"),
        ("Edward's Syndrome", "Trisomy 18", "0.03%"),
        ("Patau's Syndrome", "Trisomy 13", "0.01%"),
        ("Turner Syndrome", "A female that has a partially or totally missing X Chromosome", "0.05%"),
        ("Klinefelter Syndrome", "Where a male has an extra X chromosome", "0.15%"),
        ("Triple X Syndrome", "Where a female has an extra X Chromosome", "0.1%");'''
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        return cur.lastrowid

    def createOrganism(conn, organism): 
        #this function will input data into the organism table that will be dependent on each organism created.
        #the oragnism name will be the integer value created in hashName and will also be used as the primary key.
        sql = f'''INSERT INTO Organism(OrganismName,chromosome1,chromosome2,chromosome3,chromosome4,chromosome5,chromosome6,chromosome7,chromosome8,
        chromosome9,chromosome10,chromosome11,chromosome12,chromosome13,chromosome14,chromosome15,chromosome16,chromosome17,chromosome18,chromosome19,
        chromosome20,chromosome21,chromosome22,chromosome23)
        VALUES("{organism[0]}","{organism[1]}","{organism[2]}","{organism[3]}","{organism[4]}","{organism[5]}","{organism[6]}","{organism[7]}","{organism[8]}",
        "{organism[9]}","{organism[10]}","{organism[11]}","{organism[12]}","{organism[13]}","{organism[14]}","{organism[15]}","{organism[16]}","{organism[17]}",
        "{organism[18]}","{organism[19]}","{organism[20]}","{organism[21]}","{organism[22]}","{organism[23]}");'''
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        return cur.lastrowid

    def sqlStatement(conn, sql):
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        return cur.lastrowid

    def sqlSelect(conn, sql): 
        #used as a generic function to mass select everything as a result of a SQL statement (will be used in analysis) 
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        for row in rows:
            print(row)
        print("\n")

    def menuPostDatabase():
        #a text menu that allows the user to enter an option 
        print("""You may now analyse the database using pre-determined searches:
        a) Display all Organism Names with a condition
        b) Display all Organisms with Down Syndrome (as well as the affected chromosome)
        c) Display all Organisms with Edward's Syndrome (as well as the affected chromosome)
        d) Display all Organisms with Patau's Syndrome (as well as the affected chromosome)
        e) Display all Organisms with Turner Syndrome (as well as the affected chromosome)
        f) Display all Organisms with Klinefelter Syndrome (as well as the affected chromosome)
        g) Display all Organisms with Triple X Syndrome (as well as the affected chromosome)
        h) Display the list of simulated conditions with their associated probabilties and descriptions
        i) Display the DNA of a random healthy Organism
        j) Display the DNA for a specified Organism Name
        k) A brief overview of the biological concepts used
        l) exit""")
        choice = input().lower()
        if choice == "a": 
            #each option corresponds to a SQL function and it will output something based on the SQL statement using the SELECT function I created above
            Database.sqlSelect(conn, "SELECT OrganismName, SyndromeID FROM Linking;") 
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "b":
            Database.sqlSelect(conn, "SELECT Organism.chromosome21, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome21 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';') #is this complex enough
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "c":
            Database.sqlSelect(conn, "SELECT Organism.chromosome18, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome18 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';') #^
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "d":
            Database.sqlSelect(conn, "SELECT Organism.chromosome13, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome13 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';') #^
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "e":
            Database.sqlSelect(conn, "SELECT Organism.chromosome23, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome23 = 'X';")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "f":
            Database.sqlSelect(conn, "SELECT Organism.chromosome23, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome23 = 'XXY';")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "g":
            Database.sqlSelect(conn, "SELECT Organism.chromosome23, Linking.OrganismName FROM Organism INNER JOIN Linking ON Organism.OrganismName = Linking.OrganismName WHERE chromosome23 = 'XXX';")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "h":
            Database.sqlSelect(conn, "SELECT SyndromeName, Description, Chance FROM Syndrome;")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "i":
            Database.sqlSelect(conn, "SELECT * FROM Organism WHERE OrganismName NOT IN (SELECT OrganismName FROM Linking) ORDER BY random() LIMIT 1;")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "j":
            organismID = int(input("Please enter a specified OrganismName: "))
            Database.sqlSelect(conn, f"SELECT * FROM Organism WHERE OrganismName = {organismID};")
            time.sleep(2)
            Database.menuPostDatabase()
        elif choice == "k": 
            Database.description()
            Database.menuPostDatabase()
        elif choice == "l":
            print("Goodbye!")
            time.sleep(2)
        else:
            print("Please enter a valid option.")
            time.sleep(2)
            Database.menuPostDatabase()

    def description(): 
        print("""Many biological concepts have been used that are biologically accurate in the creation of this program;
        However, many have also been oversimplified to allow the program to run at optimal speeds.\n""")
        time.sleep(2)
        print("First of all each base used is biologically accurate with its complemtary base A (adenine) - T (thymine) and C (cystosine) - G (guanine)\n")
        time.sleep(2)
        print("Furthermore, each organism has 23 chromosomes (the biologically correct amount). This includes the sex chromosome (pair 23)\n")
        time.sleep(2)
        print("Each organism has a multiple of 3 (up to 24) number of bases. The significance of the groups of 3 is that protein synthesis occurs in groups of 3.\n")
        time.sleep(2)
        print("Finally, each genetic alteration that occurs in this program has real-world probabilities that it will occur (according to official websites)\n")


    def main():
        database = "new2.db"
        #SQL statement to create the Syndrome table
        sqlCreateSyndromeTable = """CREATE TABLE IF NOT EXISTS Syndrome ( 
            SyndromeID integer PRIMARY KEY AUTOINCREMENT,
            SyndromeName text NOT NULL,
            Description text,
            Chance text
            ); """
        
        #SQL statement to create the Organism table
        sqlCreateOrganismTable = """CREATE TABLE IF NOT EXISTS Organism (
            OrganismName integer PRIMARY KEY,
            chromosome1 text NOT NULL,
            chromosome2 text,
            chromosome3 text,
            chromosome4 text,
            chromosome5 text,
            chromosome6 text,
            chromosome7 text,
            chromosome8 text,
            chromosome9 text,
            chromosome10 text,
            chromosome11 text,
            chromosome12 text,
            chromosome13 text NOT NULL,
            chromosome14 text,
            chromosome15 text,
            chromosome16 text,
            chromosome17 text,
            chromosome18 text NOT NULL,
            chromosome19 text,
            chromosome20 text,
            chromosome21 text NOT NULL,
            chromosome22 text,
            chromosome23 text NOT NULL
            ); """

        #SQL statement to create the Linking table creating relations between Syndrome and Organism by creating a foreign composite key.
        sqlCreateLinkingTable = """CREATE TABLE IF NOT EXISTS Linking (
            OrganismName integer NOT NULL,
            SyndromeID integer NOT NULL,
            PRIMARY KEY (OrganismName, SyndromeID), 
            FOREIGN KEY (OrganismName) REFERENCES Organism(OrganismName),
            FOREIGN KEY (SyndromeID) REFERENCES Syndrome(SyndromeID)
            ); """

        conn = Database.createConnection(database)
        if conn is not None:
            #runs each of the create table sql statements
            Database.createTable(conn, sqlCreateSyndromeTable) 
            Database.createTable(conn, sqlCreateOrganismTable)
            Database.createTable(conn, sqlCreateLinkingTable)
        else:
            print("Cannot make connection with database.")

conn = Database.createConnection(dbFile)

if __name__ == "__main__":
    Database.main()
    print("Creating Database....")
    Database.createSyndrome(conn)


for row in csvFile:
    for i in range(0, 24):
        stripped = ''.join(Database.strippingLists(row[i], ["[","]",",","'"," "]))
        if len(row[i]) < 20 and len(row[i]) > 3:
            organism = []
            name = row[i]
            name = str(name.replace("[", ""))
            name = str(name.replace("]", ""))
            organism.append(name)
        elif len(row[i]) == 34 or len(row[i]) == 64 or len(row[i]) == 94 or len(row[i]) == 124:
            chromosome = stripped[0:len(stripped)//2] + "-" + stripped[len(stripped)//2:len(stripped)]
            organism.append(chromosome)
        elif len(row[i]) == 2 or len(row[i]) == 1 or len(row[i]) == 3:
            sexChromosome = row[i]
            organism.append(sexChromosome)
        else:
            niced = str(row[i].replace("'", ""))
            niced = str(niced.replace("[", ""))
            niced = str(niced.replace("]", "-"))
            niced = str(niced.replace(",", ""))
            niced = str(niced.replace(" ", ""))
            niced = str(niced.replace("--", ""))
            organism.append(niced)
    Database.createOrganism(conn, organism)
#inserts down syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '2'\nFROM Organism\nWHERE chromosome21 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';')
#inserts edward's syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '3'\nFROM Organism\nWHERE chromosome18 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';') 
#inserts patau's syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '4'\nFROM Organism\nWHERE chromosome13 LIKE " + '"%'+"-"+"%"+"-"+'%"'+';') 
#inserts turner syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '5'\nFROM Organism\nWHERE chromosome23 = 'X';") 
#inserts klinefelter syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '6'\nFROM Organism\nWHERE chromosome23 = 'XXY';") 
#inserts triple x syndrome organisms into linking
Database.sqlStatement(conn, "INSERT INTO Linking(OrganismName, SyndromeID)\nSELECT OrganismName, '7'\nFROM Organism\nWHERE chromosome23 = 'XXX';") 
Database.menuPostDatabase()