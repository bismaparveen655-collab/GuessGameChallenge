# this is while loop used to read the file line by line
'''f=open("1.txt")
line=f.readline()
while(line!=""):
    print(line)
    line=f.readline()
f.close()'''
#"for  loop used thid 
with open("1.txt") as f:
 for line in f:
     print(line)
