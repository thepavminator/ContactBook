from contactBook4 import contacts, normalize_name, is_valid_phone_number, create_contact, is_duplicate_phone, is_valid_phone_number, normalize_name, create_contact, delete_contact, update_contact, save_contacts, load_contacts
import json

def test_normalize_name():
    test_name = " JOHN  SMITH "
    actual_result = normalize_name(test_name)
    expected_result = "john smith"
    assert actual_result == expected_result

def test_is_valid_phone_number():
    test_num = "123456789"
    test_valid_num = "1234567890"
    test_inval_num = "12345abc6"
    actual_result = is_valid_phone_number(test_num)
    actual_result_valid = is_valid_phone_number(test_valid_num)
    actual_result_invalid = is_valid_phone_number(test_inval_num)
    expected_result = True
    assert actual_result is False
    assert actual_result_invalid is False
    assert actual_result_valid is True

def test_is_duplicate_phone():
    contacts.clear()
    contacts["john"] = '1234567890'
    contacts["sarah"] = '0987654321'
    actual_result = is_duplicate_phone('1234567890', 'john')
    actual_result2 = is_duplicate_phone('1234567890', 'sarah')
    actual_result3 = is_duplicate_phone('0987456123', 'sarah')
    assert actual_result is False
    assert actual_result2 is True
    assert actual_result3 is False

def test_create_contact(monkeypatch):
    contacts.clear()
    responses = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(responses))
    create_contact()
    
    assert contacts["john smith"] == "1234567890"

def test_invalid_contact_creation(monkeypatch):
    contacts.clear()
    invalid_name = iter([" ", "12345467890"])
    monkeypatch.setattr("builtins.input", lambda _: next(invalid_name))
    create_contact()
    assert contacts == {}

    contacts.clear()
    invalid_num = iter(["Mary Smith", " "])
    monkeypatch.setattr("builtins.input", lambda _: next(invalid_num))
    create_contact()
    assert "mary smith" not in contacts
    assert contacts == {}
    
def test_create_contact(monkeypatch):
    contacts.clear()
    same_name = iter(["John Smith", "7418529630"])
    monkeypatch.setattr("builtins.input", lambda _: next(same_name))
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)
    create_contact()

    duplicate_name = iter(["John Smith", "9638527410"])
    monkeypatch.setattr("builtins.input", lambda _: next(duplicate_name))
    create_contact()


    assert "john smith" in contacts
    assert contacts["john smith"] == "7418529630"
    assert len(contacts) == 1

def test_contact_delete(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    first_name_remove = "John Smith"
    monkeypatch.setattr("builtins.input", lambda _: first_name_remove)
    delete_contact()

    assert 'john smith' not in contacts
    assert 'mary smith' in contacts
    assert len(contacts) == 1

def test_nonexistent_contact_delete(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    first_name_remove = "David Jones"
    monkeypatch.setattr("builtins.input", lambda _: first_name_remove)
    delete_contact()

    assert len(contacts) == 2
    assert 'john smith' in contacts
    assert 'mary smith' in contacts
    assert contacts["john smith"] == "1234567890"
    assert contacts["mary smith"] == "0987654321"

def test_update_contact(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["John Smith", "5555555555"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    assert len(contacts) == 1
    assert contacts['john smith'] == "5555555555"

def test_invalid_contact_updates(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)
    
    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["John Smith", "8741asdf51"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    assert len(contacts) == 1
    assert contacts['john smith'] == "1234567890"

def test_duplicate_numbers(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)
        
    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()
    
    name_update = iter(["Mary Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    create_contact()

    duplicate_num = iter(["John Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(duplicate_num))
    update_contact()

    assert contacts["john smith"] == "1234567890"
    assert contacts["mary smith"] == "0987654321"
    assert len(contacts) == 2

def test_create_duplicate_contact(monkeypatch):
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: None)

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    assert len(contacts) == 1
    assert contacts["john smith"] == "1234567890"
    assert "mary smith" not in contacts

def test_json_persistence(tmp_path, monkeypatch):
    contacts.clear()
    sub_dir = tmp_path / "sub"
    sub_dir.mkdir()
    file_path = sub_dir / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()


    second_name = iter(["Mary Smith", "9876543210"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)
   

    assert data["john smith"] == "1234567890"
    assert data["mary smith"] == "9876543210"
    assert file_path.exists()

def test_load_contacts(tmp_path):
    file_path = tmp_path / "contacts.json"

    test_contacts = {
        "john smith": "1234567890",
        "mary smith": "9876543210"
        }

    with open(file_path, 'w') as file:
        json.dump(test_contacts, file, indent=4)

    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts["john smith"] == "1234567890"
    assert loaded_contacts["mary smith"] == "9876543210"

def test_load_error_file(tmp_path):
    file_path = tmp_path / "contacts.json"
    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts == {}

def test_corrupted_json(tmp_path):
    file_path = tmp_path / "contacts.json"

    file_path.write_text("{invalid json}")
    loaded_contacts = load_contacts(file_path)
    assert loaded_contacts == {}

def test_deletion_persistence(tmp_path, monkeypatch):
    contacts.clear()
    sub_dir = tmp_path / "sub"
    sub_dir.mkdir()
    file_path = sub_dir / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "9876543210"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    contact_deleted = 'john smith'
    monkeypatch.setattr("builtins.input", lambda _:  contact_deleted)
    delete_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    assert 'john smith' not in data
    assert 'mary smith' in data
    assert len(data) == 1

def test_update_contact(tmp_path, monkeypatch):
    contacts.clear()
    file_path = tmp_path / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))
    
    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["john smith", "5555555555"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    assert data["john smith"] == "5555555555"
    assert "1234567890" not in data.values()
    assert len(data) == 1

def test_update_invalid_contact(tmp_path, monkeypatch):
    contacts.clear()
    file_path = tmp_path / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))
    
    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["john smith", "123abc6789"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    assert data["john smith"] == "1234567890"
    assert len(data) == 1

def test_duplicate_update_failure(tmp_path, monkeypatch):
    contacts.clear()    
    file_path = tmp_path / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "9876543210"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    name_update = iter(["john smith", "9876543210"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    assert data["john smith"] == "1234567890"
    assert data["mary smith"] == "9876543210"
    assert len(data) == 2

def test_duplicate_creation_failure(tmp_path, monkeypatch):
    contacts.clear()    
    file_path = tmp_path / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    assert data["john smith"] == "1234567890"
    assert "mary smith" not in data
    assert len(data) == 1

def test_contact_delete(monkeypatch, tmp_path):
    file_path = tmp_path / "contacts.json"
    contacts.clear()
    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    first_name_remove = "John Smith"
    monkeypatch.setattr("builtins.input", lambda _: first_name_remove)
    delete_contact()

    loaded_contacts = load_contacts(file_path)

    assert 'john smith' not in loaded_contacts
    assert 'mary smith' in loaded_contacts
    assert loaded_contacts['mary smith'] == "0987654321"
    assert len(loaded_contacts) == 1

def test_update_persistence(tmp_path, monkeypatch):
    contacts.clear()
    file_path = tmp_path / "contacts.json"
    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["john smith", "5555555555"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    with open(file_path, 'r') as file:
        data = json.load(file)

    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts["john smith"] == "5555555555"
    assert "1234567890" not in loaded_contacts.values()
    assert len(loaded_contacts) == 1

def test_invalid_update_persistence(tmp_path, monkeypatch):
    contacts.clear()
    file_path = tmp_path / "contacts.json"
    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    name_update = iter(["john smith", "123abc5678"])
    monkeypatch.setattr("builtins.input", lambda _: next(name_update))
    update_contact()

    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts["john smith"] == "1234567890"
    assert len(loaded_contacts) == 1

def test_missing_contact_load(tmp_path):
    file_path = tmp_path / "contacts.json"

    contacts = load_contacts(file_path)

    assert contacts == {}

def test_corrupt_json(tmp_path):
    file_path = tmp_path / "contacts.json"

    file_path.write_text("{invalid json}")

    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts == {}

def test_valid_contact(tmp_path):
    file_path = tmp_path / "contacts.json"

    file_path.write_text("{ }")
    
    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts == {}

def test_multiple_contacts(monkeypatch, tmp_path):
    contacts.clear()
    file_path = tmp_path / "contacts.json"

    monkeypatch.setattr("contactBook4.save_contacts", lambda: save_contacts(file_path))

    first_name = iter(["John Smith", "1234567890"])
    monkeypatch.setattr("builtins.input", lambda _: next(first_name))
    create_contact()

    second_name = iter(["Mary Smith", "0987654321"])
    monkeypatch.setattr("builtins.input", lambda _: next(second_name))
    create_contact()

    third_name = iter(["David Jones", "5555555555"])
    monkeypatch.setattr("builtins.input", lambda _: next(third_name))
    create_contact()

    loaded_contacts = load_contacts(file_path)

    assert len(loaded_contacts) == 3
    assert loaded_contacts["john smith"] == "1234567890"
    assert loaded_contacts["mary smith"] == "0987654321"
    assert loaded_contacts["david jones"] == "5555555555"

def test_isolated_load(tmp_path):
    contacts = {"john smith" : '1234567890',
                "mary smith" : "0987654321",
                "terry joe" : "5555555555"}

    stringContacts = json.dumps(contacts)

    file_path = tmp_path / "contacts.json"
    
    file_path.write_text(stringContacts)

    loaded_contacts = load_contacts(file_path)

    assert len(loaded_contacts) == 3
    assert loaded_contacts['john smith'] == '1234567890'
    assert loaded_contacts['mary smith'] == '0987654321'
    assert loaded_contacts['terry joe'] == '5555555555'
