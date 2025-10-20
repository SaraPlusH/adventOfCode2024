# AoC 2024
import time
import copy
import re

DAY = "23"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"

connects = {}


#PART 2
def recurse( group ):

    global connects

    if len(group) == 1:

        # Need to print name of every computer in group alphabetically, joined together with commas
        print("Part 2:", end=": ")
        for g in group:
            for gg in g:
                print(gg, end=",")

        print("")
        return
    
    if len(group) == 0: print("ERROR!!!!!")

    #more than 1 grouping, need to keep checking
    #take loops from main & make more general so can expand grouping to more & more nodes in the group
    newGroup = set()

    for g in group:

        connections = []

        for i in range(len(g)): connections.append(connects.get(g[i]))

        #for each combination of nodes that connect to g, 
        #see if that combo has a connection
        for a in connections[0]:

            if a not in g:

                flag = True
                for b in range(1, len(connections)):

                    # This group will not work, so don't work with it
                    if a not in connections[b]:
                        flag = False
                        break

                #convert original group to list, add new node, sort & convert back to tuple
                #save new group to recurse on
                if flag:
                    t = list(g)
                    t.append(a)
                    t.sort()
                    temp = tuple(t)
                    newGroup.add(temp)

    recurse( newGroup )




def main():

    #read in file
    if(TEST_DATA): fileName = FILE_BASE + DAY + "_test" + FILE_END
    else: fileName = FILE_BASE + DAY + FILE_END


    file = open(fileName, 'r')
    start = time.time()
    global connects


    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            conn = line.split("-")

            found0 = connects.get(conn[0])
            found1 = connects.get(conn[1])

            if found0 != None:
                found0.append( conn[1] )
                connects[conn[0]] = found0
            else: connects[conn[0]] = [conn[1]]
            
            if found1 != None:
                found1.append( conn[0] )
                connects[conn[1]] = found1
            else: connects[conn[1]] = [conn[0]]

    file.close()

    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")

    #PART 1
    result_part1 = set()
    for c in connects:
        if c[0] == 't':
            connections = connects.get(c)

            #for each combination of nodes that connect to 't_' nodes, 
            #see if that combo has a connection
            for a in range(len(connections)):
                for b in range(a+1, len(connections)):

                    co = connects.get(connections[a])
                    if connections[b] in co: 
                        t = [c, connections[a], connections[b]]
                        t.sort()
                        temp = (t[0], t[1], t[2])
                        result_part1.add(temp)

    print("Part 1:", len(result_part1) )
    print("Running time: ", time.time() - start)        #0.009486198425292969





    #PART 2
    # Do part 1, but for ALL nodes
    result_part2 = set()
    for c in connects:
        connections = connects.get(c)

        #for each combination of nodes that connect to c, 
        #see if that combo has a connection
        for a in range(len(connections)):
            for b in range(a+1, len(connections)):

                co = connects.get(connections[a])
                if connections[b] in co: 
                    t = [c, connections[a], connections[b]]
                    t.sort()
                    temp = (t[0], t[1], t[2])
                    result_part2.add(temp)
    
    recurse( result_part2 )

    print("Running time: ", time.time() - start)    #2.7600746154785156


main()
