import pickle
from datetime import date

def save_obj(obj, name):
    """Saves a Python object to a pickle file."""
    try:
        with open(f'obj/{name}.pkl', 'wb') as f:
            pickle.dump(obj, f, 0)
    except (pickle.PicklingError, IOError) as e:
        print(f"Error saving object {name}: {e}")

def load_obj(name):
    """Loads a Python object from a pickle file."""
    try:
        with open(f'obj/{name}.pkl', 'rb') as f:
            return pickle.load(f)
    except (pickle.UnpicklingError, IOError, EOFError) as e:
        print(f"Error loading object {name}: {e}")
        return None # Return None or an empty object to prevent crashes

def yers(age):
    """Returns the correct Russian declension for the word 'year'."""
    if age % 10 == 1 and age % 100 != 11:
        return 'год'
    elif 2 <= age % 10 <= 4 and (age % 100 < 10 or age % 100 >= 20):
        return 'года'
    else:
        return 'лет'

def calculate_age(born):
    """Calculates age from a datetime.date object."""
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def chk(a, b):
    """Checks if a is divisible by b. Returns 1 if true, 0 otherwise."""
    if b == 0:
        return 0 # Avoid division by zero
    return 1 if a % b == 0 else 0

def what_v(voices):
    """Maps an internal voice name to a display name."""
    voice_map = {
        'smoky': 'NRX',
        'levitan': 'Борис',
        'oksana': 'Оксана',
        'jane': 'Джейн',
        'kolya': 'Колян',
        'dude': 'Артем',
        'tanya': 'Таня',
        'tatyana_abramova': 'Элис'
    }
    return voice_map.get(voices, '')

def bets(response=None):
    """Converts a bet string to integer values."""
    bet_map = {
        '5💎': (5, 1), '5': (5, 1),
        '10💎': (10, 2), '10': (10, 2),
        '15💎': (15, 3), '15': (15, 3),
        '30💎': (30, 6), '30': (30, 6),
    }
    return bet_map.get(str(response), (0, 0))

def smile_score(number):
    """Returns a score emoji based on a number."""
    if number < 9:
        return '✅'
    elif number == 9:
        return '🎯'
    else:
        return '❌'

def choices_photo(choices=None, id_talker=None, item=None):
    """Selects a photo ID for the game based on VIP status."""
    q = load_obj('dict_users')
    if not q or (id_talker not in q) or (item not in q):
        perk = 0
    else:
        perk = 1 if q.get(id_talker, {}).get('perk', 0) > 0 or q.get(item, {}).get('perk', 0) > 0 else 0

    standard_photos = {
        1: 'photo-179410262_456239245', 2: 'photo-179410262_456239246',
        3: 'photo-179410262_456239247', 4: 'photo-179410262_456239248',
        5: 'photo-179410262_456239249', 6: 'photo-179410262_456239250',
    }
    perk_photos = {
        1: 'photo-179410262_456239239', 2: 'photo-179410262_456239240',
        3: 'photo-179410262_456239241', 4: 'photo-179410262_456239242',
        5: 'photo-179410262_456239243', 6: 'photo-179410262_456239244',
    }

    photo_set = perk_photos if perk else standard_photos
    return photo_set.get(choices, '')
