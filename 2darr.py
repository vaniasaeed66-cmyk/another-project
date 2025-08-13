# arr name = [[initial value for i in range (ROW] for j in range (COL)]
Board = [0 for i in range (7) for j in range (6)]
print (Board)
#arrName [row][col]
Board [3][5] = 2 #stores 2 in row 3 col 5
print (Board [3][5]) #prints it
print (Board)

for row in range (6):
    for col in range (7):
        print(Board[row][col], end ="")
    print ()

#ask user for the total salesperson in the company
#store sales for each salesperson for each month of the year in 2d array

totalsp = int (input("enter total salesperson"))
sales = [[0 for i in range [12]]for j in range (totalsp)]

for row in range (12):
    for col in range (totalsp):
        print ["enter sales for salesperson {0} for month {1}".format(row+1, col+1)]
        sales[row][col]=int(input())

        for row in range (12):
            for col in range (totalsp):
                print (sales[row][col], end="") #" " instead of printing in separate line THIS PRINTS IT IN THE same line
            print () 

#output highest sales and sales person in each month, highest sales month for each sales person
# and salesperson with the highest sales thoroughout the year    
highest = 0
for row in range (total sp):
            if sales [index] = highest 
            then highest = [index]
            print =("highest salesperson is")

for col in range (12)
if sales [col][index] = highest 
then highest = [col][index]
print = ("highest sales are")

for row in range (total sp):
            for col in range (12): 
                [col][index] > highest 
                then highest = [col][index]

#2 player tick tack toe using 2d array
player1 = int(input("enter your value"))
player2 = int(input("enter your value"))
game = [0 for row in range (3) for col in range (3)]

for row in range [3]:
    for col in range (3):
        print ("enter values for row and col") 
        player1 [row][col] = int (input ())

for row in range [3]:
    for col in range (3):
        print ("enter values for row and col") 
        player2 [row][col] = int (input ())


tictactoe [[O for row in range (3)] for col in range (3)]
for i in range (9):
p1r=int(input ("enter row choice for player 1: ")) p1c-int (input("enter col choice for player 1:
")）
p2r-int (input ("enter row choice for player 2:
"))
p2c=int (input ("enter col choice for player 2: ")) for row in range (3):
for col in range (3):
if tictactoe[p1r-1][pic-1]=="/":
pir-int (input ("enter empty row choice for player 1: ")) pic-int (input ("enter empty col choice for player 1: "))
if tictactoe[p1r-2][p1c-2] -"x":
p2r-int (input("enter empty row choice for player 2: ")) p2c-int (input ("enter empty col choice for player 2: "))
if tictactoe[p1r-1][p1c-1]=-0 or tictactoe [p2г-1][p2c-1]--0:
tictactoe[p1г-1][p1c-1]-"x" tictactoe[p2г-1][p2c-1]-"/"
for row in range (3):
for col in range (3):
print (tictactoe[row][col], end-*
print()








