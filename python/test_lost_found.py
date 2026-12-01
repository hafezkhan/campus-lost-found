"""Tests for the Campus Lost & Found classes in lost_item.py and lost_found_system.py."""

# import pytest and the classes we want to test
import pytest
from lost_item import LostItem
from lost_found_system import LostFoundSystem


def make_system():
    """Return a system with two Lost items (101 and 102)."""
    system = LostFoundSystem()
    system.add_item(LostItem(101, "Laptop", "Electronics", "Library"))
    system.add_item(LostItem(102, "Water Bottle", "Personal", "Cafeteria"))
    return system


# Independent tests (1-4)

def test_register_item():
    """Test 1: check that a new item is added and starts as Lost."""
    system = LostFoundSystem()
    # a new ID is added
    assert system.add_item(LostItem(101, "Laptop", "Electronics", "Library")) == True
    # every new item starts as Lost
    assert system.search_item(101).get_status() == "Lost"


def test_duplicate_item_id():
    """Test 2: check that a second item with the same ID is rejected."""
    system = make_system()
    # same ID as an existing item is rejected
    assert system.add_item(LostItem(101, "Phone", "Electronics", "Gym")) == False
    # the original item is kept
    assert system.search_item(101).get_name() == "Laptop"


def test_search_existing_and_missing_item():
    """Test 3: check that search returns the item, or None if it is missing."""
    system = make_system()
    # an existing item is found and shown with __str__
    assert str(system.search_item(102)) == "102 | Water Bottle | Personal | Cafeteria | Lost"
    # a missing ID gives None
    assert system.search_item(999) == None


def test_claim_item():
    """Test 4: check that claiming a Lost item changes it to Claimed."""
    system = make_system()
    assert system.claim_item(101) == True
    assert system.search_item(101).get_status() == "Claimed"


# AI-assisted tests from ChatGPT (5-9)

def test_invalid_inputs():
    """Test 5 (ChatGPT): check that invalid IDs and invalid text raise ValueError."""
    # zero, negative, decimal, text, None and True are not valid IDs
    for bad_id in [0, -1, 1.5, "10", None, True]:
        with pytest.raises(ValueError):
            LostItem(bad_id, "Laptop", "Electronics", "Library")
    # empty or spaces-only text is not allowed
    for bad_text in ["", "   "]:
        with pytest.raises(ValueError):
            LostItem(1, bad_text, "Electronics", "Library")
        with pytest.raises(ValueError):
            LostItem(1, "Laptop", bad_text, "Library")
        with pytest.raises(ValueError):
            LostItem(1, "Laptop", "Electronics", bad_text)
    # Mission 3 retest: text that is not a string is not allowed
    for bad_text in [None, 123]:
        with pytest.raises(ValueError):
            LostItem(1, bad_text, "Electronics", "Library")
        with pytest.raises(ValueError):
            LostItem(1, "Laptop", bad_text, "Library")
        with pytest.raises(ValueError):
            LostItem(1, "Laptop", "Electronics", bad_text)
    # ChatGPT's example used only 2 of the 4 arguments
    with pytest.raises(TypeError):
        LostItem(101, "Black Backpack")


def test_duplicate_ids_and_equality(capsys):
    """Test 6 (ChatGPT): check duplicate IDs and that same-ID items are equal (Case 1)."""
    system = LostFoundSystem()
    item1 = LostItem(101, "Laptop", "Electronics", "Library")
    item2 = LostItem(101, "Phone", "Electronics", "Cafeteria")
    # same ID, different name are equal
    assert item1 == item2
    # the duplicate is rejected and the first item is kept
    assert system.add_item(item1) == True
    assert system.add_item(item2) == False
    assert system.search_item(101) is item1
    # only 1 item is displayed
    system.display_items()
    assert len(capsys.readouterr().out.strip().splitlines()) == 1
    # different ID, same name is not equal
    assert item1 != LostItem(102, "Laptop", "Electronics", "Library")


def test_repeated_claim_actions():
    """Test 7 (ChatGPT): check that a second claim returns False (Case 2)."""
    system = LostFoundSystem()
    item = LostItem(201, "Wallet", "Accessories", "Lecture Hall")
    system.add_item(item)
    # first claim works
    assert system.claim_item(201) == True
    assert item.get_status() == "Claimed"
    # second claim changes nothing
    assert system.claim_item(201) == False
    assert item.mark_claimed() == False
    assert item.get_status() == "Claimed"
    # a missing ID cannot be claimed
    assert system.claim_item(999) == False
    # ChatGPT's example called claim_item on a LostItem, but it is in LostFoundSystem
    with pytest.raises(AttributeError):
        item.claim_item()


def test_load_invalid_records_and_load_twice(tmp_path, capsys):
    """Test 8 (ChatGPT): check that bad records are skipped and loading twice does not double (Case 3)."""
    file_path = tmp_path / "items.txt"
    # 3 valid lines and 6 invalid ones
    file_path.write_text(
        "101,Laptop,Electronics,Library,Lost\n"
        "102,Phone,Electronics,Cafeteria,Claimed\n"
        "101,Tablet,Electronics,Lab,Lost\n"
        "abc,Wallet,Accessories,Hall,Lost\n"
        "-5,Keys,Accessories,Library,Lost\n"
        "103,,,,Lost\n"
        "104,Bag,Accessories,Library,Unknown\n"
        "105,Watch,Accessories\n"
        "106,Book,Stationery,Library,Lost\n",
        encoding="utf-8"
    )
    system = LostFoundSystem()
    # only the 3 valid lines load
    assert system.load_items(file_path) == 3
    assert system.search_item(102).get_status() == "Claimed"
    assert system.search_item(106) != None
    # empty fields, invalid status and missing fields are skipped
    assert system.search_item(103) == None
    assert system.search_item(104) == None
    assert system.search_item(105) == None
    # loading the same file again still gives 3, not 6
    assert system.load_items(file_path) == 3
    capsys.readouterr()
    system.display_items()
    assert len(capsys.readouterr().out.strip().splitlines()) == 3
    # statuses are unchanged
    assert system.search_item(102).get_status() == "Claimed"
    assert system.search_item(101).get_status() == "Lost"


def test_save_reload_and_missing_file(tmp_path, capsys):
    """Test 9 (ChatGPT, corrected): check save/reload and that a missing file keeps the records."""
    system = LostFoundSystem()
    item1 = LostItem(301, "Laptop", "Electronics", "Library")
    item2 = LostItem(302, "Wallet", "Accessories", "Cafeteria")
    # this name contains a comma, so it must not be saved
    item3 = LostItem(303, "Phone, Case", "Electronics", "Lab")
    system.add_item(item1)
    system.add_item(item2)
    system.add_item(item3)
    item1.mark_claimed()
    file_path = tmp_path / "saved_items.txt"
    assert system.save_items(file_path) == 2
    new_system = LostFoundSystem()
    assert new_system.load_items(file_path) == 2
    assert new_system.search_item(301).get_status() == "Claimed"
    assert new_system.search_item(302).get_status() == "Lost"
    assert new_system.search_item(303) == None
    capsys.readouterr()
    # corrected: load a missing file into a system that already has items
    assert new_system.load_items(tmp_path / "does_not_exist.txt") == 0
    # check the error message
    assert "Error: File not found! 0 records loaded." in capsys.readouterr().out
    # old records are still there
    assert new_system.search_item(301) != None
    assert new_system.search_item(302) != None
