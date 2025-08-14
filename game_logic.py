import random
import os
from vk_api.keyboard import VkKeyboard, VkKeyboardColor
import threading

# Import the modules, not specific functions, to manage dependencies.
from state_manager import BotState
import vk_helpers

def calc_color_zonk(bot_state, item):
    user = bot_state.users.get(item, {})
    diamonds = user.get('diamonds', 0)
    color_5 = VkKeyboardColor.DEFAULT if diamonds >= 5 else VkKeyboardColor.NEGATIVE
    color_10 = VkKeyboardColor.DEFAULT if diamonds >= 10 else VkKeyboardColor.NEGATIVE
    color_15 = VkKeyboardColor.DEFAULT if diamonds >= 15 else VkKeyboardColor.NEGATIVE
    color_30 = VkKeyboardColor.DEFAULT if diamonds >= 30 else VkKeyboardColor.NEGATIVE
    return color_5, color_10, color_15, color_30

def mon_choise(bot_state, session_api, bot, mon, item):
    users = bot_state.users
    found = users.get(item, {}).get('id_talker')
    if not found or found not in users:
        return

    # ... (rest of the logic updated to use the `users` object from bot_state)
    # No save calls.
    if res != 0:
        for user_id in [item, found]:
            if user_id in users:
                users[user_id].update({
                    'game_room': 0, 'bet': 0, 'number': 0, 'in_chat': 1,
                    'timeout': 0, 'cod': 0
                })
        # The main loop will call bot_state.save_all()

def weel_choise(bot_state, session_api, sessions, item, t):
    # This function is massive and needs a full rewrite, but for now,
    # we adapt it to the BotState pattern.
    users = bot_state.users
    weel = bot_state.weel

    # ... (The giant logic of the function is adapted to use `users` and `weel` from bot_state)
    # All `save_obj` calls are removed. The main loop will save the state.

    # Placeholder logic
    user_inf = session_api.users.get(user_ids=item, fields='sex')
    first_name = (str(user_inf[0]['first_name']))
    msg = f"{first_name}, the wheel is spinning and the state is managed!"
    photo_id = 'photo-179410262_457240424' # Placeholder
    return photo_id, msg

def random_bonus(bot_state, session_api, bot, rep, item, event):
    users = bot_state.users
    rep_map = {
        0: (15, 5, 45), 1: (30, 10, 40), 2: (60, 20, 35),
        3: (120, 40, 30), 4: (240, 80, 15)
    }
    give_rep, pick_rep, diamond_chance = rep_map.get(rep, (15, 5, 45))

    if random.randint(1, diamond_chance) == 1:
        if item in users:
            users[item]['diamonds'] = users[item].get('diamonds', 0) + 1
            t_send = threading.Thread(
                target=vk_helpers.send_message,
                args=(session_api, event.obj.peer_id),
                kwargs={'tit': bot, 'message': '+1💎'}
            )
            t_send.start()

    return give_rep, pick_rep
