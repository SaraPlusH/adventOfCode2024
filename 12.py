# AoC 2024
import time
import copy
import re

DAY = "12"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


map = []
boundary = "#"

class garden:
    def __init__(self, row, column, name, perim, hinge):
        self.icon = name                 #Char
        spot = (row, column)
        self.locations = set()
        self.locations.add(spot)
        self.perim = perim
        self.hinge = hinge
        self.check = False


    def getArea(self): return len(self.locations)

    def addLoc( self, row, column ):
        spot = (row, column)
        self.locations.add( spot )

    def findLoc( self, row, column ):
        spot = (row, column)
        if spot in self.locations: return True
        else: return False
    
    def setPerim( self, newVal ): self.perim += newVal

    def setHinge( self, newVal ): self.hinge += newVal

    def printG( self ):
        print(self.icon, " has [", self.locations, "] and perim ", self.perim, " and ", self.hinge, " hinges" )




class square:
    def __init__(self, row, column, name, perim, hinge):

        self.icon = name                 #Char
        self.perim = perim
        self.hinge = hinge

        self.row = row
        self.col = column

        self.attached = set()

    #All neighboring squares w/ same icon
    def addLoc( self, row, column ):
        spot = (row, column)
        self.attached.add( spot )
    
    def findLoc( self, row, column ):
        spot = (row, column)
        if spot in self.attached: return True
        else: return False


def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')
    start = time.time()

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            templine = boundary + line + boundary     #add to prevent going outside array
            map.append(list(templine))

    file.close()

    tempStr = []
    for x in range(len(map[0])): tempStr.append(boundary)
    
    map.insert(0, tempStr)   #add to prevent going outside array
    map.append(tempStr)      #add to prevent going outside array


    gardens = []
    squares = []
    wrapAroundHinges = []        #store the caddy corner cell if the hinge is surrounded on all sides w/ another/different garden
                                    #these won't get found by below check

    #get info for each square
    for r in range(1, len(map)):
        for c in range(1, len(map[r])):

            sq = map[r][c]
            if sq == "#": continue

            perim = 4
            hinges = 0
            sides = []
            squares.append( square( r, c, sq, perim, hinges ) )

            if (map[r-1][c] == sq): 
                perim -= 1
                squares[-1].addLoc( r-1, c )
            else: sides.append("A")

            if (map[r+1][c] == sq): 
                perim -= 1
                squares[-1].addLoc( r+1, c )
            else: sides.append("B")
            
            if (map[r][c-1] == sq): 
                perim -= 1
                squares[-1].addLoc( r, c-1 )
            else: sides.append("C")

            if (map[r][c+1] == sq): 
                perim -= 1
                squares[-1].addLoc( r, c+1 )
            else: sides.append("D")

            squares[-1].perim = perim

            #Part 2, calculate "hinges"
            if (("A" in sides) and ("C" in sides)):     #top L corner
                hinges += 1

                if((map[r-1][c] == map[r-1][c-1]) and (map[r-1][c-1] == map[r][c-1]) and 
                    (map[r][c-1] == map[r-1][c])):
                    temp = (r-1, c-1)
                    wrapAroundHinges.append(temp)

            if (("B" in sides) and ("C" in sides)):     #Bottom L corner
                hinges += 1
                
                if((map[r][c-1] == map[r+1][c-1]) and (map[r+1][c-1] == map[r+1][c]) and 
                    (map[r+1][c] == map[r][c-1])):
                    temp = (r+1, c-1)
                    wrapAroundHinges.append(temp)

            if (("B" in sides) and ("D" in sides)):     #Bottom R corner
                hinges += 1
                
                if((map[r+1][c] == map[r+1][c+1]) and (map[r+1][c+1] == map[r][c+1]) and 
                    (map[r][c+1] == map[r+1][c])):
                    temp = (r+1, c+1)
                    wrapAroundHinges.append(temp)

            if (("A" in sides) and ("D" in sides)):     #top R corner
                hinges += 1
                
                if((map[r-1][c] == map[r-1][c+1]) and (map[r-1][c+1] == map[r][c+1]) and 
                    (map[r][c+1] == map[r-1][c])):
                    temp = (r-1, c+1)
                    wrapAroundHinges.append(temp)

            squares[-1].hinge = hinges


    #do initial check to make larger units of squares ("gardens")
    for s in squares:

        mergeFlag = False

        #see if that char already in gardens
        for g in gardens:
            if(g.icon == s.icon):

                #do checks : can we merge s into this g?
                for i in s.attached:

                    if i in g.locations:    #if s & g share a square, we can merge them
                        mergeFlag = True    #flip flag if we merged s into g
                        g.setPerim( s.perim )
                        g.setHinge( s.hinge )
                        for j in s.attached: g.addLoc( j[0], j[1] )

                        break
                
                if mergeFlag: break


        if not mergeFlag:
            gardens.append( garden( s.row, s.col, s.icon, s.perim, s.hinge ) )
            for ii in s.attached: gardens[-1].addLoc( ii[0], ii[1] )

            

    gg = 0
    while( gg < len(gardens)):

        hh = gg + 1

        while( hh < len(gardens)):
            r = 0
            c = 0

            #if they have the same name/icon, 
            if( (gardens[gg].icon == gardens[hh].icon) ):

                #Compare locations to see if there's overlap
                for x in gardens[hh].locations:
                    if x in gardens[gg].locations:
                        r = x[0]
                        c = x[1]
                        break
                
                #if there's overlap, make a "new" garden that's a combination of the two
                if r != 0:

                    tempGard = garden( r, c, gardens[hh].icon, gardens[hh].perim, gardens[hh].hinge )
                    tempGard.setPerim( gardens[gg].perim )
                    tempGard.setHinge( gardens[gg].hinge )

                    for sh in gardens[hh].locations:
                        r = sh[0]
                        c = sh[1]
                        tempGard.addLoc( r, c)
                
                    for sg in gardens[gg].locations:
                        r = sg[0]
                        c = sg[1]
                        tempGard.addLoc( r, c )

                    #put that new garden into gg's location & rm hh (now part of gg)
                    gardens[gg] = tempGard
                    gardens.pop(hh)

                    hh = gg     #reset hh to gg (will then do the +1 at end of loop to keep searching)

            hh += 1

        gg += 1
    
    
    #PART 2 check, need to find the finalized garden w/ the wrap around hinges & add that hinge into the garden
    for f in wrapAroundHinges:
        r = f[0]
        c = f[1]

        for p in gardens:
            if p.findLoc( r, c ):
                p.setHinge(1)
                break





    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")

    part1_result = 0
    part2_result = 0
    for jj in gardens:
        part1_result += (jj.getArea() * jj.perim)
        part2_result += (jj.getArea() * jj.hinge)


    print("Part 1:", part1_result )         #3235434 is too high
    print("Part 2:", part2_result )
    print("Running time: ", time.time() - start)    #1.1036882400512695


main()
