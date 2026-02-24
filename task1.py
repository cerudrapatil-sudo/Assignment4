try:
    file="sample.txt"
    with open(file,"rt") as fh:
        print("Reading file content : ")
        data=fh.readlines()
        c=1
        for i in data:
            print(f"Line {c}: {i}",end="")
            c=c+1
except FileNotFoundError:
    print(f"Error: The file '{file}' was not found.")
except Exception:
    print("something went wrong !!!")
else:
    print("\ndone ! ")
finally:
    print("---------------------------------")
            