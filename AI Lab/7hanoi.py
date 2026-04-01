def toh(num, source, aux, target):
    if num == 1:
        print("Move disk 1 from", source, "to", target)
        return
    
    toh(num-1, source, target, aux)
    print("Move disk", num, "from", source, "to", target)
    toh(num-1, aux, source, target)

# Number of disks
numdisks = 3

toh(numdisks, "A", "B", "C")