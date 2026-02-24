try:
    file="output.txt"
    with open(file,"wt") as fh:
        print("----------------------------------")
        print(f"file {file} created successfully")
        print("----------------------------------")
        data=input("Enter text to write to the file: ")
        data=data+"\n"
        fh.write(data)
        print(f"Data successfully written to {file}")
        print("----------------------------------")
    with open(file,"at") as fh:
        while True:
            s=input("Add more(yes/no)")
            if s.lower()== "yes":
                data=input("\nEnter additional text to append: ")
                data=data+"\n"
                fh.write(data)
                print(f"Data successfully appended to {file}")
                print("----------------------------------")
            elif s.lower()== "no":
                break
            else :
                print("Invalid choice !!!\n")
    print("----------------------------------")

    with open(file,"rt") as fh:
        print(f"Final content of {file}: ")
        data=fh.read()
        print(data)

except FileNotFoundError:
    print(f"Error: The file '{file}' was not found.")
except Exception:
    print("something went wrong !!!")
else:
    print("\ndone ! ")
finally:
    print("---------------------------------")