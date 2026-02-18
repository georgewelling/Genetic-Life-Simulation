import tkinter as tk 
import random 
import time, string
import csv

allHashes = []
myFile = open("test.csv", "w") #clears the csv file
myFile.close()

class Organism():
    def __init__(self, state):
        self.name = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8)) 
        #an almost unique naming system there are 36 possible characters, 
        #A-Z, 0-9 and we are choosing 9 of these characters to be joined together.
        #The chance that they are the same can be used working out using Pascal's Triangle 
        #(36C8) = 30,260,340 meaning there is a 1 in 30,260,340 chance of it being the same name as another organism.
        self.hashedNames = []
        Organism.hashName(self)
        self.state = state
        self.sexChromosomes = Organism.defineSex(self)
        self.dna = Organism.defineChromosomes(self)
        Organism.appendingToCSV(self)
        
    def defineChromosomes(self):
        #sets all the 23 chromosomes each organism will have (one piece of DNA)
        dna = []
        selection = ["A", "T", "C", "G"] 
        #pairs are G-C and A-T 
        for i in range(0, 22): 
            #22 pairs of chromosomes with the addition of the sex chromosomes as pair number 23 
            chromosomes = []
            bases = []
            numOfBases = random.choice([3, 6, 9, 12])
            for i in range(0, numOfBases):
                bases.append(random.choice(selection))
            complementaryBases = []
            for j in range(0, numOfBases): 
                #creates the complimentary pairing of the randomly generated chromosome
                if bases[j] == "A":
                    complementaryBases.append("T")
                elif bases[j] == "T":
                    complementaryBases.append("A")
                elif bases[j] == "C":
                    complementaryBases.append("G")
                else:
                    complementaryBases.append("C")
            chromosomes.append(bases)
            chromosomes.append(complementaryBases)
            dna.append(chromosomes)
        #down syndrome (trisomy 21)
        downSyndromeRandomNumber = random.randint(1, 700)
        if downSyndromeRandomNumber == 700:  
            #1 in 700 chance for down syndrome in real life 
            bases = []
            for i in range(0, numOfBases):
                bases.append(random.choice(selection))
            downSyndromeChromosome = dna[20] 
            #adding an extra chromosome to the 21st pair (trisomy 21)
            downSyndromeChromosome.insert(2, bases)
            dna[20] = downSyndromeChromosome
        #edwards syndrome (trisomy 18)
        edwardsSyndromeRandomNumber = random.randint(1, 4000)
        if edwardsSyndromeRandomNumber == 4000:  
            #1 in 2000-6000 (average 1 in 4000) chance for edwards syndrome in real life 
            bases = []
            for i in range(0, numOfBases):
                bases.append(random.choice(selection))
            edwardsSyndromeChromosome = dna[17] 
            #adding an extra chromosome to the 18th pair (trisomy 18)
            edwardsSyndromeChromosome.insert(2, bases)
            dna[17] = edwardsSyndromeChromosome
        #pataus syndrome (trisomy 13)
        patausSyndromeRandomNumber = random.randint(1, 13000)
        if patausSyndromeRandomNumber == 13000:  
            #1 in 10000-16000 (average 13000) chance for pataus syndrome in real life 
            bases = []
            for i in range(0, numOfBases):
                bases.append(random.choice(selection))
            patausSyndromeChromosome = dna[12] 
            #adding an extra chromosome to the 13th pair (trisomy 13)
            patausSyndromeChromosome.insert(2, bases)
            dna[12] = patausSyndromeChromosome
        #turner syndrome 
        turnerSyndromeRandomNumber = random.randint(1, 2000) 
        #replicating the 1 in 2000 chance that a (female) child can develop turner syndrome 
        if turnerSyndromeRandomNumber == 2000 and self.sexChromosomes == "XX": 
            #checking the "XX" chromosome making sure that the organism is a female
            self.sexChromosomes = "X" 
            #sets the sex chromosome to this as turner syndrome means that a female has a partially or fully missing X chromosome
        #klinefelter syndrome 
        klinefelterSyndromeRandomNumber = random.randint(1, 650) 
        #replicates the 1 in 650 chance 
        if klinefelterSyndromeRandomNumber == 650 and self.sexChromosomes == "XY": 
            #only occurs in males therefore checking for "XY"
            self.sexChromosomes = "XXY" 
            #changes the sex chromosomes to this
        #triple x syndrome 
        tripleXSyndromeRandomNumber = random.randint(1, 1000) 
        #replicates the 1 in 1000 chance 
        if tripleXSyndromeRandomNumber == 1000 and self.sexChromosomes == "XX": 
            #only occurs in females 
            self.sexChromosomes = "XXX" 
            #changes the sex chromosome to this 
        return dna

    def defineSex(self):
        sex = random.choice(["XX", "XY"]) 
        #random choice between male (XY) and female (XX)
        return sex

    def appendingToCSV(self): 
        myFile = open("test.csv", "a", newline="")
        writer = csv.writer(myFile)
        if len(self.dna[20]) == 3:
            print(f"{self.hashedNames} has Down Syndrome (Trisomy 21)")
        if len(self.dna[17]) == 3:
            print(f"{self.name} has Edward's Syndrome (Trisomy 18)")
        if len(self.dna[12]) == 3:
            print(f"{self.name} has Patau's Syndrome (Trisomy 13)")
        if len(self.sexChromosomes) == 1:
            print(f"{self.name} has Turner Syndrome")
        if self.sexChromosomes == "XXY":
            print(f"{self.name} has Klinefelter Syndrome")
        if self.sexChromosomes == "XXX":
            print(f"{self.name} has Triple X Syndrome")
        csvAppend = [self.hashedNames, self.dna[0], self.dna[1], self.dna[2], self.dna[3], self.dna[4], self.dna[5], self.dna[6], self.dna[7], self.dna[8], self.dna[9], self.dna[10], self.dna[11], self.dna[12], self.dna[13], self.dna[14], self.dna[15], self.dna[16], self.dna[17], self.dna[18], self.dna[19], self.dna[20], self.dna[21], self.sexChromosomes]
        writer.writerow(csvAppend) 
        #appends the data for each organism into a new row in a csv file
        myFile.close()
            
    def return_state(self):
        return self.state 
        #needed to check the state of the organism in question to see how we can apply Conway's rules of life. 

    def hashName(self): 
        #a function used in order to change the name into a number that can be used for a primary key in a database
        key = ''.join(random.choices(string.ascii_uppercase, k=4))
        total = 0
        nTotal = 0
        kTotal = 0 
        hashed = ""
        for char in self.name:
            total += ord(char)
        for letter in key:
            kTotal =+ ord(letter)
        total = total * 17852
        nums = list(str(total))
        for num in nums:
            nTotal += int(num)
        factor = nums[0] + nums[1] + nums[2] + nums[3]
        nTotal *= int(factor)
        next = (nTotal//4) * kTotal
        nums.reverse()
        factor = nums[0] + nums[1] + nums[2] + nums[3]
        next *= int(factor)
        next += 173
        for i in range(0, len(str(next)), 2):
            total = 0
            snext = str(next)
            temp = snext[i:i+2]
            for number in temp: 
                total += int(number)
            hashed += str(total)
        intHashed = int(hashed)
        intHashed = Organism.collisionCheck(self, intHashed)
        return intHashed
        

    def collisionCheck(self, total): 
        #there is a very low chance that there are collisions so the program is efficient therefore this function should only run once or twice maximum.
        if total not in allHashes:
            self.hashedNames.append(total)
            allHashes.append(total)
        else:
            Organism.collisionCheck(self, total+1) 
            #runs the check again to see if it needs to be run again.
        return total 

inputting = True
while inputting == True: 
    try:        
        GRID_SIZE = int(input("Please enter the size of the habitat (~25-75): ")) 
        #size of grid
        SCALE = int(input("Please enter the size of each organism (~3-12): ")) 
        #how big each organism is
        DELAY = int(input("Please enter the time delay you would like before the continuation of the program (1=1 millisecond delay (fast), 1000=1 second delay (slow)): ")) 
        #time delay between each phase of reproduction
        GENERATIONS = int(input("Please enter the number of generations you would like to produce: "))  
        #how many generations need to be produced until the simulation stops 
        inputting = False
    except ValueError as e:
        print("Value error please enter integers only.")

class Model(object):  
    ALIVE = 1
    DEAD = 0

    def __init__(self, size):
        self.size = size 
        self.matrix = [[Organism(Model.DEAD) for x in range(size)] for y in range(size)] 
        #makes a square of sizes size which are all the colour of the dead organism (black) 
     
    def random_seed(self):
        #make a grid of random squares
        self.matrix = [[Organism(random.randint(Model.DEAD, Model.ALIVE)) 
                        #randomly chooses if each individual cell is alive or dead in the habitat
                            for x in range(self.size)]
                                for y in range(self.size)]

    def neighbour_count(self, x, y):
        #count neighbours to the organism
        count = 0
        for dy in range(y-1, y+2):
            for dx in range(x-1, x+2):
                xx = dx % self.size
                yy = dy % self.size
                if not (xx == x and yy == y) and self.matrix[yy][xx].return_state():
                    count += 1
        return count

    def tick(self):
        #conway rules of life https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life
        nmatrix=[]
        for y in range(self.size):
            row=[]
            for x in range(self.size):
                nc = self.neighbour_count(x, y)
                if self.matrix[y][x].return_state() == Model.ALIVE and (nc<2 or nc>3): 
                    #if the neighbour count is <2 (underpopulation) or >3 (overpopulation) then the organism dies
                    row.append(Organism(Model.DEAD))
                elif self.matrix[y][x].return_state() == Model.DEAD and nc == 3: 
                    #if the neighbour count is 3 then a dead organism comes alive (reproduction)
                    row.append(Organism(Model.ALIVE))
                else:
                    row.append(self.matrix[y][x])
            nmatrix.append(row)
        self.matrix = nmatrix

class View(object):
    #view the matrix
    ALIVE = '#00FF00'#green
    DEAD = '#000000'#black
    DIED = '#0000FF'#blue.

    def __init__(self, parent, size, scale):
        self.parent = parent
        self.size = size
        self.scale = scale

        #canvas
        self.canvas = tk.Canvas(
                self.parent,
                height = size * scale,
                width = size * scale
                )
        self.canvas.config(bg='black')
        self.canvas.pack()

        #make the individual boxes for cells
        self.boxes = []
        for y in range(size):
            row = []
            for x in range(size):
                tlx = x * scale #top left x coordinate
                brx = x * scale + scale #bottom right x coordinate 
                tly = y * scale #top left y coordinate
                bry = y * scale + scale # bottom right y coordinate
                row.append(
                    self.canvas.create_rectangle(
                        tlx, tly, brx, bry,
                        fill='black',
                        width=0
                        )
                    )
            self.boxes.append(row)

    def draw(self, matrix):
        #draw the matrix
        for y in range(self.size):
            for x in range(self.size):
                tid = self.boxes[y][x]
                if matrix[y][x].return_state() == Model.ALIVE: 
                    #checks if the organism in the place the program is checking is alive
                    self.canvas.itemconfig(tid, fill=View.ALIVE) 
                    #changes the colour of the cell to the alive colour (green)
                elif matrix[y][x].return_state() == Model.DEAD:
                    self.canvas.itemconfig(tid, fill=View.DEAD)

    def update(self, matrix):
        #update the grid
        for y in range(self.size):
            for x in range(self.size):
                tid = self.boxes[y][x]
                fillc = self.canvas.itemcget(tid, 'fill')
                if fillc == View.ALIVE and matrix[y][x].return_state() == Model.DEAD: #dead
                    self.canvas.itemconfig(tid, fill=View.DIED)
                elif fillc != View.ALIVE and matrix[y][x].return_state() == Model.ALIVE: #alive
                    self.canvas.itemconfig(tid, fill=View.ALIVE)
                elif fillc != View.ALIVE and fillc != View.DEAD: #Dying
                    self.canvas.itemconfig(tid, fill="#0000{:02X}".format(
                        int(fillc[1:],16)-5)
                        )

class Main(object):
    def __init__(self):
        self.root = tk.Tk()
        self.model = Model(GRID_SIZE)
        self.view = View(self.root, GRID_SIZE, SCALE)
        self.gen = 0
        self.model.random_seed()
        self.view.draw(self.model.matrix)
        self.start_time = time.time()
        self.root.after(DELAY, self.process)

    def process(self):
        self.model.tick() 
        print(self.gen)
        #causes an update in the model 
        self.view.update(self.model.matrix) 
        #update the view with the updated grid from the model
        if self.gen < GENERATIONS:
            self.gen += 1 
            #after each tick of the program, the generation count goes up 1 until it reaches the specified number by the user. 
            self.root.after(DELAY, self.process) 
            #does another update after the set delay by the user 
        else:
            print("Elapsed time: {}".format(time.time() - self.start_time)) 
            #the user can look at the time at the end of each run through and see how the parameters they have used affect the time
            time.sleep(1)

    def run(self):
        """Go into the Tk main processing loop."""
        #starts the mainloop in tkinter
        self.root.mainloop()

if __name__ == "__main__":
    controller = Main()
    controller.run()
