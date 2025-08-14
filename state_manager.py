import pickle
import os

class BotState:
    """
    Manages the bot's state by loading and saving data from pickle files.
    This centralizes data access and reduces redundant disk I/O.
    """
    def __init__(self, obj_dir='obj/'):
        """
        Initializes the state by loading all known pickle files from the object directory.
        """
        self.obj_dir = obj_dir
        if not os.path.exists(self.obj_dir):
            os.makedirs(self.obj_dir)

        # Load all pkl files into attributes
        self.users = self._load_obj('dict_users') or {}
        self.weel = self._load_obj('weel') or {}
        self.convers = self._load_obj('convers') or 0
        self.list_duhs = self._load_obj('list_duhs') or []
        self.que = self._load_obj('que') or []
        self.all_list = self._load_obj('all_list') or []
        self.third_list = self._load_obj('third_list') or []
        self.deleted_items = self._load_obj('deleted_items') or []
        self.newsletter = self._load_obj('newsletter') or {}
        self.repost = self._load_obj('repost') or {}
        self.status_bot = self._load_obj('status_bot') or 1  # Default to 'on'
        self.zonk = self._load_obj('zonk') or {}

    def _load_obj(self, name):
        """Loads a single object from a pickle file."""
        filepath = os.path.join(self.obj_dir, f'{name}.pkl')
        if not os.path.exists(filepath):
            return None
        try:
            with open(filepath, 'rb') as f:
                return pickle.load(f)
        except (pickle.UnpicklingError, IOError, EOFError) as e:
            print(f"Could not load object '{name}': {e}. Returning None.")
            return None

    def _save_obj(self, obj, name):
        """Saves a single object to a pickle file."""
        filepath = os.path.join(self.obj_dir, f'{name}.pkl')
        try:
            with open(filepath, 'wb') as f:
                pickle.dump(obj, f, 0)
        except (pickle.PicklingError, IOError) as e:
            print(f"Could not save object '{name}': {e}.")

    def save_all(self):
        """Saves all state objects back to their respective files."""
        print("Saving all bot states...")
        self._save_obj(self.users, 'dict_users')
        self._save_obj(self.weel, 'weel')
        self._save_obj(self.convers, 'convers')
        self._save_obj(self.list_duhs, 'list_duhs')
        self._save_obj(self.que, 'que')
        self._save_obj(self.all_list, 'all_list')
        self._save_obj(self.third_list, 'third_list')
        self._save_obj(self.deleted_items, 'deleted_items')
        self._save_obj(self.newsletter, 'newsletter')
        self._save_obj(self.repost, 'repost')
        self._save_obj(self.status_bot, 'status_bot')
        self._save_obj(self.zonk, 'zonk')
        print("Save complete.")
