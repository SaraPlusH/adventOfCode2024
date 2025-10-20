# AoC 2024

DAY = "1"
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


    values1 = []
    values2 = []

    flag = True
    while (flag == True):
        line = file.readline()

        if not line:
            flag = False
        else:
            line = line.strip()
            line = line.split("   ")
            
            values1.append(int(line[0]))
            values2.append(int(line[1]))

    file.close()



    values1.sort()
    values2.sort()

    part1 = 0
    part2 = 0
    for i in range(len(values1)):
        part1 += abs(values1[i] - values2[i])
        part2 += (values1[i] * values2.count(values1[i]))




    print("RUNNING AoC 2024 Day " + DAY + " Puzzle:")
    print("Part 1:", part1)
    print("Part 1:", part2)




main()
