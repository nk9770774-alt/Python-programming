num=int(input("Enter an number:"))
citizen="yes"
if(num>=18):
    if(citizen=="yes"):
        print("Eligible to vote")
    else:
        print("Not Eligible to vote")
else:
    print("Nothing")