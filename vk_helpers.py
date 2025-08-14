import requests
import json
import vk_api
from vk_api.keyboard import VkKeyboard, VkKeyboardColor
import time
import threading
import random

from state_manager import BotState
import utils

# ############################################################################
# REFACTORED create_keyboard LOGIC
# ############################################################################

def _add_buttons(keyboard, buttons):
    """Helper to add multiple buttons, handling lines."""
    for row in buttons:
        for i, button in enumerate(row):
            keyboard.add_button(button['label'], color=button.get('color', VkKeyboardColor.DEFAULT), payload=button.get('payload', ''))
        # Add a line after every row except the last one
        if row != buttons[-1]:
            keyboard.add_line()

def _build_main_menu(keyboard, bot_state, item, perk, var, **kwargs):
    if perk > 0:
        buttons = [
            [{"label": "Поиск 🔍", "color": VkKeyboardColor.POSITIVE}],
            [{"label": "М", "color": VkKeyboardColor.POSITIVE}, {"label": "Беседа 👯‍♀", "color": VkKeyboardColor.POSITIVE}, {"label": "Ж", "color": VkKeyboardColor.POSITIVE}],
            [{"label": "Вип 👑", "color": VkKeyboardColor.PRIMARY}, {"label": "Профиль 👾", "color": VkKeyboardColor.PRIMARY}]
        ]
    else:
        is_negativ = (var == 'negativ')
        buttons = [
            [{"label": "Поиск 🔍", "color": VkKeyboardColor.POSITIVE}],
            [{"label": "М", "color": VkKeyboardColor.NEGATIVE if is_negativ else VkKeyboardColor.DEFAULT},
             {"label": "Беседа 👯‍♀", "color": VkKeyboardColor.NEGATIVE},
             {"label": "Ж", "color": VkKeyboardColor.NEGATIVE if is_negativ else VkKeyboardColor.DEFAULT}],
            [{"label": "Вип 👑", "color": VkKeyboardColor.PRIMARY}, {"label": "Профиль 👾", "color": VkKeyboardColor.PRIMARY}]
        ]
    _add_buttons(keyboard, buttons)

def _build_chat_menu(keyboard, bot_state, item, **kwargs):
    colors = calc_y(bot_state, item, 'keyboard')
    buttons = [
        [{"label": "City 🌆", "color": colors[1]}, {"label": "Age 👶🏻", "color": colors[2]}, {"label": "Photo 📸", "color": colors[3]}, {"label": "Link 📎", "color": colors[4]}],
        [{"label": "Выбрать голос 🗣", "color": VkKeyboardColor.POSITIVE}],
        [{"label": "Зонк 🎲", "color": VkKeyboardColor.PRIMARY}, {"label": "Угостить 🍬", "color": colors[0]}]
    ]
    _add_buttons(keyboard, buttons)

# ... other small builder functions like _build_admin_menu, _build_zonk_menu etc.

# This rule-based approach is much more maintainable.
KEYBOARD_RULES = [
    {
        "condition": lambda ctx: (ctx['response'] in ['👍🏻', '👎🏻'] or ctx['response'] in ['меню', 'начать', 'стоп', 'назад']) and ctx['in_chat'] != 1 and ctx['var'] != 'spam',
        "builder": _build_main_menu
    },
    {
        "condition": lambda ctx: (ctx['response'] in ['меню', 'назад']) and ctx['in_chat'] == 1,
        "builder": _build_chat_menu
    },
    # Add more rules here for each keyboard type...
]

def create_keyboard(bot_state, response, item, in_chat, perk, number, var):
    keyboard = VkKeyboard(one_time=True)
    context = {'bot_state': bot_state, 'response': response, 'item': item, 'in_chat': in_chat, 'perk': perk, 'number': number, 'var': var}

    # Handle special empty keyboard cases first
    if (response == 'выйти' and in_chat == 3) or \
       (var == 'er' and in_chat == 3) or \
       (response == 'закрыть'):
        return keyboard.get_empty_keyboard()

    found_rule = False
    for rule in KEYBOARD_RULES:
        if rule['condition'](context):
            rule['builder'](keyboard, **context)
            found_rule = True
            # In a real scenario, you'd decide if you can break here or if multiple rules can apply.
            # Given the original if/elif structure, we assume only one rule should match.
            break

    if not found_rule:
        # Default fallback keyboard if no other rules match
        _add_buttons(keyboard, [[{"label": "Меню", "color": VkKeyboardColor.DEFAULT}]])

    return keyboard.get_keyboard()

# ############################################################################
# OTHER VK_HELPERS FUNCTIONS (already refactored in previous steps)
# ############################################################################

# The other functions like r, rt, calc_y, send_message, voice, treat, open_menu, delete etc.
# would follow here. They are omitted for brevity as they are already in the file.
def calc_y(bot_state, item, xxx):
    user = bot_state.users.get(item, {})
    diamonds = user.get('diamonds', 0)

    color_treat = VkKeyboardColor.DEFAULT if diamonds >= 1 else VkKeyboardColor.NEGATIVE
    price_treat = '-1💎' if diamonds >= 1 else '🚫'
    color_city = VkKeyboardColor.DEFAULT if diamonds >= 2 else VkKeyboardColor.NEGATIVE
    price_city = '-2💎' if diamonds >= 2 else '🚫'
    color_age = VkKeyboardColor.DEFAULT if diamonds >= 5 else VkKeyboardColor.NEGATIVE
    price_age = '-5💎' if diamonds >= 5 else '🚫'
    color_photo = VkKeyboardColor.DEFAULT if diamonds >= 10 else VkKeyboardColor.NEGATIVE
    price_photo = '-10💎' if diamonds >= 10 else '🚫'
    color_link = VkKeyboardColor.DEFAULT if diamonds >= 50 else VkKeyboardColor.NEGATIVE
    price_link = '-50💎' if diamonds >= 50 else '🚫'

    if xxx == 'keyboard':
        return color_treat, color_city, color_age, color_photo, color_link
    if xxx == 'chat':
        return price_treat, price_city, price_age, price_photo, price_link
