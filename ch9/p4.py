def generatetable(n)
    table=""
    for i in range(1,11):
        table+=(f"{n}x{i}={n*i}")
        with open(f"tables\table of {n}.txt","w")as f:
            f.write(table)
            for i in range (2,21):
                generatetable(i)