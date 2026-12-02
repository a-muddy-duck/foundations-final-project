def construct_table(list_ans, tup_ans, set_ans, dict_ans):
    print("| Collection type | Allows duplicates? | Mutable? | Ordered? | Indexed? |")
    print("| --------------- | ------------------ | -------- | -------- | -------- |")
    print(f"| List            | {list_ans[0]:18} | {list_ans[1]:8} | {list_ans[2]:8} | {list_ans[3]:8} |")
    print(f"| Tuple           | {tup_ans[0]:18} | {tup_ans[1]:8} | {tup_ans[2]:8} | {tup_ans[3]:8} |")
    print(f"| Set             | {set_ans[0]:18} | {set_ans[1]:8} | {set_ans[2]:8} | {set_ans[3]:8} |")
    print(f"| Dictionary      | {dict_ans[0]:18} | {dict_ans[1]:8} | {dict_ans[2]:8} | {dict_ans[3]:8} |")

def main():
    list_ans = list_properties()
    tup_ans = tuple_properties()
    set_ans = set_properties()
    dict_ans = dictionary_properties()
    construct_table(list_ans, tup_ans, set_ans, dict_ans)
    
def list_discover():
    return list_discover
    
def list_properties(list_discover):
    list_dupe = list_discover[0]
    list_change = list_discover[1]
    list_order = list_discover[2]
    list_index = list_discover[3]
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
    print("Make a five-item set using the syntax { , } that includes a duplicate value.")
    return set_discover

def set_properties():
    set_dupe = "no"
    set_change = "no"
    set_order = "no"
    set_index = "no"
    set_ans = [set_dupe, set_change, set_order, set_index]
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