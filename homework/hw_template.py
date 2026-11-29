# ----------------------------------------------
#        Name: (add your name)
#       Peers: (add any collaborators)
#  References: (add any resources you used)
# ----------------------------------------------

# Do not modify this function.
def import_madlib_skeleton():
    """retrieves and returns text of madlib"""
    madlib_file = open("madlib_skeleton.txt")
    madlib = madlib_file.read()
    madlib_file.close()
    return madlib
# end of what not to modify

def fill_in_blanks():
    # write your code here; it should all be written before the provided lines.
    # make sure the variables are named exactly as written in the instructions.
    
    # do not modify the rest of this function.
    filled_blanks_dict = {"profname" : profname, "temperature_adj" : temperature_adj,
                     "tech_adj" : tech_adj, "student_adj" : student_adj,
                     "bev_noun" : bev_noun, "move_verb" : move_verb, "smith_building_name" : smith_building_name,
                     "tech_noun" : tech_noun, "onomatopoeia" : onomatopoeia, "superlative" : superlative,
                     "verb_sequence" : verb_sequence, "adverb" : adverb, "int_students" : int_students,
                     "plural_noun" : plural_noun}
    return(filled_blanks_dict)

def get_adverb():
    pass

def get_move_verb():
    pass

def get_plural_noun():
    pass

# Do not modify this function
def main():
    madlib = import_madlib_skeleton()
    filled_blanks_dict = fill_in_blanks()
    print(madlib.format_map(filled_blanks_dict))
    
# Do not modify these two lines
if __name__ == "__main__":
    main()