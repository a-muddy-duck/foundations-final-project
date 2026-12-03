def construct_table(list_ans, tup_ans, set_ans, dict_ans):
    print("| Collection type | Allows duplicates? | Mutable? | Ordered? | Indexed? |")
    print("| --------------- | ------------------ | -------- | -------- | -------- |")
    print(f"| List            | {list_ans[0]:18} | {list_ans[1]:8} | {list_ans[2]:8} | {list_ans[3]:8} |")
    print(f"| Tuple           | {tup_ans[0]:18} | {tup_ans[1]:8} | {tup_ans[2]:8} | {tup_ans[3]:8} |")
    print(f"| Set             | {set_ans[0]:18} | {set_ans[1]:8} | {set_ans[2]:8} | {set_ans[3]:8} |")
    print(f"| Dictionary      | {dict_ans[0]:18} | {dict_ans[1]:8} | {dict_ans[2]:8} | {dict_ans[3]:8} |")

def main():
    set_properties()
    list_ans = list_properties()
    tup_ans = tuple_properties()
    set_ans = set_properties()
    dict_ans = dictionary_properties()
    construct_table(list_ans, tup_ans, set_ans, dict_ans)
    
def list_properties():
    list_dupe = "yes"
    list_change = "yes"
    list_order = "yes"
    list_index = "yes"
    list_ans = [list_dupe, list_change, list_order, list_index]
    return list_ans

def tuple_properties():
    tup_dupe = "yes"
    tup_change = "no"
    tup_order = "yes"
    tup_index = "yes"
    tup_ans = [tup_dupe, tup_change, tup_order, tup_index]
    return tup_ans

def set_discover():
    print("*****")
    print("Moving on: what are the properties of sets?")
    #todo: Try to make a five-item set using the syntax { , } that includes a duplicate value.
    set1 = {"cherry", "vanilla", "chocolate", "cherry", "strawberry"}
    print(set1)
    set_dupe = input("Did making a duplicate work? ")
    #todo: Try to change the first element in that set to a different value.
    try: #mutability
        print("Try changing the first element in this set.")
        set1[0] = "oreo"
    except TypeError:
        print("TypeError: 'set' object does not support item assignment")
        set_change = input("Did changing a value in the set work? ")
    try: #ordered/indexed
        print("Try retrieving the value of element 2.")
        print(set1[2])
    except TypeError:
        print("TypeError: 'set' object is not subscriptable")
        set_index = input("Did getting the value at a specified position work? ")
    #todo: run the program again. what happens to the order of the set?
    print("If you were to run the program again, what would set1 look like printed?\n{'vanilla', 'strawberry', 'cherry', 'chocolate'}")
    set_order = input("The output is shuffled from one runthrough to the next. Are sets ordered? ")
    return set_dupe, set_change, set_index, set_order

def set_properties():
    set_dupe, set_change, set_index, set_order = set_discover()
#     set_dupe = "no"
#     set_change = "no"
#     set_order = "no"
#     set_index = "no"
    set_ans = [set_dupe, set_change, set_index, set_order]
    return set_ans

def dictionary_properties():
    dict_dupe = "no"
    dict_change = "yes"
    dict_order = "yes"
    dict_index = "yes"
    dict_ans = [dict_dupe, dict_change, dict_order, dict_index]
    return dict_ans

if __name__ == "__main__":
    main()