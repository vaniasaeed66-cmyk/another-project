def addnode ():
    nodedata= int(input("enter node data"))
    if freenode <=12 :
        arraynodes[freenode, 0] = -1
        arraynodes[freenode, 1]=-1
        arraynodes[freenode, 2]=-1
        if rootpointer == -1:
        rootpointer = 0
    else:
        placed = False
        currentnode = rootpointer
        while placed == False:
            if nodedata < arraynodes[currentnode, 1]:
                arraynodes[currentnode,0]==-1:
                arraynodes[currentnode,0]=0
                placed = True
            else:
                nodedata=arraynodes[currentnode, 0]
        else:
            currentnode=arraynodes[currentnode,2]
    freenode = freenode + 1
    else:
    output ("tree is full")

                 