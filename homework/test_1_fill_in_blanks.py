import pytest
import example_solution
from unittest.mock import patch
import sys

valids = ["Jordan", "blue steampunk brilliant", "cocoa", 2, "Bass", "Tablet", "BOOM!", "crunchiest", "run a marathon", "Scandalously", 9, "heirloom apples"]

def test_1_1_name(capsys, monkeypatch):
    valids_1_1 = valids[0] = "jordAn"
    user_inputs = iter(valids_1_1)
    with monkeypatch.context() as m:
        m.setattr('builtins.input', lambda _: next(user_inputs))
        example_solution.fill_in_blanks()
    captured = capsys.readouterr()
    expected = "Jordan"
    assert expected in captured.out, "Tip: Did you put in title case?"
    
# def test_1_2_adjectives(capsys, monkeypatch):
#     valids_1_2 = (valids[1] = )
#     user_inputs = iter(valids_1_2)
#     with monkeypatch.context() as m:
#         m.setattr('builtins.input', lambda _: next(user_inputs))
#         example_solution.fill_in_blanks()
#     captured = capsys.readouterr()
#     expected = "blue", "steampunk", "brilliant"
#     assert expected in captured.out, "Tip: Check word separation."

def test_1_4_move_verb(capsys, monkeypatch):
    user_inputs = iter(valids)
    with monkeypatch.context() as m:
        m.setattr('builtins.input', lambda _: next(user_inputs))
        example_solution.fill_in_blanks()
    captured = capsys.readouterr()
    expected = "boogie"
    assert expected in captured.out, "Tip: Check your get_move_verb() function."

def test_1_7_onomatopoeia(capsys, monkeypatch):
    valids_1_7 = valids[8] = "boom"
    user_inputs = iter(valids_1_7)
    with monkeypatch.context() as m:
        m.setattr('builtins.input', lambda _: next(user_inputs))
        example_solution.fill_in_blanks()
    captured = capsys.readouterr()
    expected = "BOOM!"
    assert expected in captured.out, "Tip: Make sure the user's input prints in all caps with an exclamation point."

# ---
# import pytest
# import example_solution
# 
# @pytest.mark.parametrize(
#     "inputs, expected, tip",
#     [
#         (["jordAn", "20", "Seattle"], "Jordan", "Check name capitalization."),
#         (["Jordan", "", "Seattle"], "Unknown", "Check blank age condition."),
#         (["Jordan", "20", ""], "Seattle", "Check blank city condition.")
#     ]
# )
# def test_fill_in_blanks(capsys, monkeypatch, inputs, expected, tip):
#     user_inputs = iter(inputs)
#     with monkeypatch.context() as m:
#         m.setattr('builtins.input', lambda _: next(user_inputs))
#         example_solution.fill_in_blanks()
#     captured = capsys.readouterr()
#     assert expected in captured.out, f"Tip: {tip}"