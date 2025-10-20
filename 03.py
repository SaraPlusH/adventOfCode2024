# AoC 2024
import copy
import re

DAY = "3"
TEST_DATA = True
TEST_DATA = False

FILE_BASE = "inputD"
FILE_END = ".txt"


def main():
    #read in file
    if(TEST_DATA):
        fileName = FILE_BASE + DAY + "_test" + FILE_END
    else:
        fileName = FILE_BASE + DAY + FILE_END

    file = open(fileName, 'r')


    result = 0
    result2 = 0
    flag = True
    part2Flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            #print(line)
            splitLine = re.findall("mul\([0-9]+,[0-9]+\)", line)
            splitLine2 = re.findall("mul\([0-9]+,[0-9]+\)|don't\(\)|do\(\)", line)
            #print(splitLine)
            print(splitLine2)

            #Part 1
            for i in splitLine:
                temp = i.strip("mul(")
                temp = temp.strip(")")
                temp = temp.split(",")

                if ((int(temp[0]) < 1000) and (int(temp[1]) < 1000)):
                    #print(temp[0], ", ", temp[1], " = ", (int(temp[0]) * int(temp[1])))
                    result += (int(temp[0]) * int(temp[1]))
                #else: print("Bad result: ", temp[0], ", ", temp[1])

            #Part 2
            #part2Flag = True  (don't reset to True at the beginning of EACH line, only at start of txt input)
            for j in splitLine2:
                if(j == "do()"):
                    part2Flag = True
                    print("Flipping Flag to True")
                elif(j == "don't()"):
                    part2Flag = False
                    print("Flipping Flag to False")
                else:
                    temp2 = j.strip("mul(")
                    temp2 = temp2.strip(")")
                    temp2 = temp2.split(",")

                    if (part2Flag and (int(temp2[0]) < 1000) and (int(temp2[1]) < 1000)):
                        print("Good result", temp2[0], ", ", temp2[1], " = ", (int(temp2[0]) * int(temp2[1])))
                        result2 += (int(temp2[0]) * int(temp2[1]))
                    elif (not part2Flag): print("Flag off, so skipping ", j)
                    else: print("Bad result: ", temp2[0], ", ", temp2[1])                    

    
    file.close()
    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", result)
    print("Part 2:", result2)   #69346806 is too high (get this result if part2Flag is reset for each line)



main()
