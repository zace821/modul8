import os
os.system("cls")
def fortsätt():
    input("Skriv vad som helst för att fortsätta: ")
    os.system("cls")
#1
def add(x, y) :
    return x + y 
number1 = int(input("Välj ett nummer: "))
number2 = int(input("Välj ett till nummer: "))

sum = add(number1, number2)
print(f"summan av dina två tal är {sum}")
fortsätt()


#2
def user_name():
    name = input("Vad heter du?: ")
    print(f"hej {name}")
user_name()
fortsätt()

#3
names = ["Mike Hawk", "Mole Lester", "Anne Onym"]
def print_names():
    output = ""
    for n in names:
        output += n.capitalize() +"\n"
    return output 
        
    print("\n\n")
def name_list_add():
    
    names.append(answer)
    

def name_list_substract():  
    
    names.pop(answer -1)
    

def name_list_change():
    
    names[answer_wich -1] = answer_name
    




while True:
    answer_add = input("vill du lägga till ett namn? ja/j nej/n: ")
    if answer_add.lower() == "ja" or answer_add.lower() == "j":
        answer = input("Skriv namnet du vill lägga till: ")
        name_list_add()
        
        print(print_names())
    else:
        print("Du skrev inte ja/j så progremet fortsätter \n\n")


    answer_substract = input("Vill du ta bort ett namn från listan? ja/j nej/n: ")
    if answer_substract.lower() == "ja" or answer_substract.lower() == "j":
        answer = int(input("Skriv vilket namn du vill ta bort 1, 2, 3, osv: "))
        name_list_substract()

        print(print_names())
    else:
        print("Du skrev inte ja/j så programet fortsätter \n\n")


    answer_change = input("Vill du ändra på en av namnen i listan? ja/j nej/n: ")
    if answer_change.lower() == "ja" or answer_change.lower() == "j":
        answer_wich = int(input("Vilket namn vill du ändra? 1, 2, 3, osv: "))
        answer_name = input("Vad vill du att det nya namnet ska vara?: ")
        name_list_change()
        print(print_names())

    stop_or_retry = input("vill du stänga ner programet? ja/j  nej/n: ")
    if stop_or_retry.lower() == "ja" or stop_or_retry.lower() == "j":
        break
    else:
        continue 

#4
print("Välkommen till miniräknar-programet!!!\n\n")

def calc():
    if y =="*":
        z = int(input(f"Vilket tal vill du {y} med?: "))
        return print(x * z)


    elif y== "/":
        z = int(input(f"Vilket tal vill du {y} med?: "))
        return print(x / z)

    elif y =="-":
        z = int(input(f"Vilket tal vill du {y} med?: "))
        return print(x + z)

    elif y == "+":
        z = int(input(f"Vilket tal vill du {y} med?: "))
        return print(x - z)

    

while True:
    x = int(input("Vällj vilket tal somhelst: "))
    y = input("Vad vill du ha för räknesätt? * / - +")

    calc()
    stop = input("Vill du stoppa Programet? ja/j nej/n: ")
    if stop.lower == "ja" or stop.lower == "j":
        break
    else:
        continue



    

        