# AoC 2024
import copy

DAY = "2"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"




#Part 2
def part2(line):

    first = (int(line[0]) - int(line[1]))

    if((first == 1) or (first == 2) or (first == 3)): 
        return goingDown( line )
    
    elif((first == (-1)) or (first == (-2)) or (first == (-3))): 
        return goingUp( line )
    
    else: 
        #print("Inside Part2: Skip this line, result is :", first)
        return 0
    


#PART 1
def goingUp( level ):
    for i in range(1, len(level)):
        sub = (int(level[i - 1]) - int(level[i]))
        if( (sub >= 0) or ( sub <= (-4))): return 0
    return 1

def goingDown( level ):
    for i in range(1, len(level)):
        sub = (int(level[i - 1]) - int(level[i]))
        if( (sub <= 0) or ( sub >= (4))): return 0
    return 1



def main():
    #read in file
    if(TEST_DATA):
        fileName = FILE_BASE + DAY + "_test" + FILE_END
    else:
        fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')

    map = []

    #result = 0
    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            line = line.split(" ")
            map.append(line)

            #Part 1 Calc 
            #first = (int(line[0]) - int(line[1]))
            #if((first == 1) or (first == 2) or (first == 3)): 
            #    result += goingDown( line )
            #elif((first == (-1)) or (first == (-2)) or (first == (-3))): 
            #    result += goingUp( line )
            #else: print("Skip this line, result is :", first)

    
    file.close()
    
    
    #Part 2 Calc
    result_1 = 0
    result_2 = 0

    for i in map:
        
        if (part2(i) == 1):
            #print("Got result with initial ", i)
            result_1 += 1
            result_2 += 1
        else:
            for j in range(len(i)):
                tempLine = copy.deepcopy(i)
                tempLine.pop(j)
                #print(tempLine)

                if (part2(tempLine) == 1):
                    result_2 += 1
                    #print("Finally Got result with ", tempLine)
                    break

    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result_1)
    print("Part 2:", result_2)


main()
