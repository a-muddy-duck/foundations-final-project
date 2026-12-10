chevron = "\033[1;35;49m>>>\033[0;0m "
def step(instr):
    print(f"\033[0;30;47m{instr}\033[0;0m")
def header(label):
    print(f"\033[1;37;46m{label}\033[0;0m")
def construct_table(list_ans, tup_ans, set_ans, dict_ans):
    print("| Collection type | Allows duplicates?  | Mutable? | Ordered? | Indexed? |")
    print("| --------------- | ------------------- | -------- | -------- | -------- |")
    print(f"| List            | {list_ans[0]:19} | {list_ans[1]:8} | {list_ans[2]:8} | {list_ans[2]:8} |")
    print(f"| Tuple           | {tup_ans[0]:19} | {tup_ans[1]:8} | {tup_ans[2]:8} | {tup_ans[3]:8} |")
    print(f"| Set             | {set_ans[0]:19} | {set_ans[1]:8} | {set_ans[2]:8} | {set_ans[3]:8} |")
    print(f"| Dictionary      | {dict_ans[0]} values, {dict_ans[1]} keys | {dict_ans[1]:8} | {dict_ans[2]:8} | {dict_ans[3]:8} |")
#TODO: jordan's feedback: add more spacing, check if answers are correct at the end
def main():
    header("This activity explores the properties of various collection types: lists, tuples, sets, and dictionaries.")
    step("To move between lines, hit enter. Answer questions about properties when they come up with a yes or no.")
    print(f'\033[0;30;47mLines starting with "\033[1;35;47m>>>\033[0;30;47m" represent what is printed to the console.\033[0;0m')
    print()
    list_ans = list_properties()
    tup_ans = tuple_properties()
    set_ans = set_discover()
    dict_ans = dictionary_properties()
    print("Your answers are in the table below.\n")
    construct_table(list_ans, tup_ans, set_ans, dict_ans)
    print("\n(Tip: you can copy this table into a Markdown text program like Obsidian for easy access.)")
    
def list_properties():
    header("Easiest one first: how do lists behave?")
    step(f"I'm saving a five-item list:")
    print(f'''list1 = ["sunny", "rainy", "cloudy", "sunny"]''')
    list1 = ["sunny", "rainy", "cloudy", "sunny"]
    print(f"print(list1)\n{chevron}{list1}")
    list_dupe = (input("Did making a duplicate work? "))
    step(f'Try changing the first element in this list.')
    print('list1[0] = "foggy"')
    list1[0] = "foggy"
    print(f"print(list1)\n{chevron}{list1}")
    list_change = input("Were you able to change the list? ")
    step(f"Grab the value of the last element.")
    print(f"print(list1[3])\n{chevron}{list1[3]}")
    list_order_index = input("Could you get the value of that element? ")
    list_ans = [list_dupe, list_change, list_order_index]
    return list_ans

def tuple_properties():
    print("\n*****\n")
    header("Next up: tuples!")
    step('''I'm making a tuple:''')
    print(f'tuple1 = ("soft", "lentil", "orange juice", "twang", "lentil")')
    tuple1 = ("soft", "lentil", "orange juice", "twang", "lentil")
    print(f"print(tuple1)\n{chevron}{tuple1}")
    tup_dupe = input("Was the duplicate value preserved? ")
    try:
        step('''Now I'm going to change the last element to "clay".''')
        print('tuple1[4] = "clay"')
        tuple1[4] = "clay"
    except TypeError:
        print(f"{chevron}\033[0;31;49mTypeError: 'tuple' object does not support item assignment \033[0;0m")
        tup_change = input("Can you change a value within a tuple? ")
    step("Now we'll test if tuples are ordered and indexed.\nCan we retrieve the second element's value?")
    print("print(tuple1[1])")
    print(chevron, tuple1[1])
    tup_index = input("Are they indexed? ")
    tup_order = input("Are tuples ordered? ")
    tup_ans = [tup_dupe, tup_change, tup_order, tup_index]
    return tup_ans

def set_discover():
    print("\n*****\n")
    header("Moving on: what are the properties of sets?")
    #todo: Try to make a five-item set using the syntax { , } that includes a duplicate value.
    step("I'm saving a five-item set:")
    print('set1 = {"cherry", "vanilla", "chocolate", "cherry", "strawberry"}')
    set1 = {"cherry", "vanilla", "chocolate", "cherry", "strawberry"}
    print(f"print(set1)\n{chevron}{set1}")
    set_dupe = input("Did making a duplicate work? ")
    #todo: Try to change the first element in that set to a different value.
    try: #mutability
        step('Try changing the first element in this set.')
        print('set1[0] = "oreo"')
        set1[0] = "oreo"
    except TypeError:
        print(f"{chevron}\033[0;31;49mTypeError: 'set' object does not support item assignment \033[0;0m")
        set_change = input("Did changing a value in the set work? ")
    try: #ordered/indexed
        step("Try retrieving the value of element 2.")
        print("print(set1[2])")
        print(f"{chevron}{set1[2]}")
    except TypeError:
        print(f"{chevron}\033[0;31;49mTypeError: 'set' object is not subscriptable \033[0;0m")
        set_index = input("Did getting the value at a specified position work? ")
    #todo: run the program again. what happens to the order of the set?
    step("If you were to run the program again, what would set1 look like printed?")
    print(f"{chevron}{'vanilla', 'strawberry', 'cherry', 'chocolate'}")
    step("The printed output is shuffled from one runthrough to the next.")
    set_order = input("Are sets ordered? ")
    set_ans = [set_dupe, set_change, set_index, set_order]
    return set_ans

def dictionary_properties():
    print("\n*****\n")
    header("Finally: how do dictionaries differ from other containers?")
    step("I'm creating two dictionaries, starting with a duplicate value:")
    print("dict1 = {'Liechtenstein' : 'Swiss franc', 'Spain' : 'Euro', 'Japan' : 'Japanese yen', 'Latvia' : 'Euro'}")
    dict1 = {'Liechtenstein' : 'Swiss franc', 'Spain' : 'Euro', 'Japan' : 'Japanese yen', 'Latvia' : 'Euro'}
    print(f"print(dict1)\n{chevron}{dict1}")
    dict_dupe_value = input("Can dictionaries include duplicate values? ")
    step("The second dictionary has a duplicate key:")
    print("dict2 = {'United States' : 'US Dollar', 'Namibia' : 'Namibian dollar', 'Namibia' : 'South African rand', 'Uzbekistan' : 'Uzbekistani som'}")
    dict2 = {'United States' : 'US Dollar', 'Namibia' : 'Namibian dollar', 'Namibia' : 'South African rand', 'Uzbekistan' : 'Uzbekistani som'}
    print(f"print(dict2)\n{chevron}{dict2}")
    dict_dupe_key = input("Can dictionaries have duplicate keys? ")
    dict_change = "yes"
    dict_order = "yes"
    dict_index = "yes"
    dict_ans = [dict_dupe_value, dict_dupe_key, dict_change, dict_order, dict_index]
    return dict_ans

if __name__ == "__main__":
    main()