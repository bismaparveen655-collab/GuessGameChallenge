with open("1.txt") as f:
    content=f.read()
if("hello" in content):
    print("hello is present")
else:  
     print("hello is not present")