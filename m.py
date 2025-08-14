import vk_api
import random
from data import token

# It's better to handle the session and api object in the main part of your application,
# not in the global scope of a module.
# This is a placeholder for where the main application logic would be.

def get_vk_api_session():
    """Initializes and returns the VK API session."""
    # It's recommended to use only one authentication method.
    # Token-based authentication is standard for bots.
    vk_session = vk_api.VkApi(token=token)
    return vk_session.get_api()

def send_bulk_message(session_api, message, user_ids, sticker_id=None, attachment=None):
    """
    Sends a message to a list of users.

    Args:
        session_api: The authenticated VK API session.
        message (str): The message text to send.
        user_ids (list): A list of user IDs to send the message to.
        sticker_id (int, optional): The ID of the sticker to send.
        attachment (str, optional): The attachment to send.
    """
    print(f"Starting message dispatch to {len(user_ids)} users.")
    if sticker_id:
        print(f"Using sticker ID: {sticker_id}")

    for user_id in user_ids:
        try:
            session_api.messages.send(
                user_id=user_id,
                title='✦N.R.X✦',
                message=message,
                random_id=random.randint(-2147483648, +2147483648),
                sticker_id=sticker_id,
                attachment=attachment
            )
        except vk_api.exceptions.ApiError as vk_error:
            # Proper logging should be implemented here.
            print(f"Error sending message to user {user_id}: {vk_error}")

if __name__ == '__main__':
    # This is an example of how the main application loop would work with the new structure.
    print("m.py is being run as a script.")

    # 1. Initialize the VK API session
    api = get_vk_api_session()
    print("VK API session initialized.")

    # 2. Initialize the BotState
    # This loads all data from files into memory once at startup.
    from state_manager import BotState
    bot_state = BotState()
    print("Bot state loaded from files.")

    # 3. The main application loop would start here (e.g., using Long Polling)
    # Inside the loop, you would call functions from vk_helpers and game_logic,
    # passing the `api` and `bot_state` objects to them.

    # Example: A user sends the "!menu" command
    # user_id = 12345 # The ID of the user who sent the command
    # from vk_helpers import open_menu
    # open_menu(bot_state, api, response='меню', item=user_id, bot='✦N.R.X✦', var=0)

    # 4. After handling an event that might change the state, save it.
    # This is much more efficient than saving after every small change.
    # bot_state.save_all()
    # print("Bot state saved.")

    # Example usage of send_bulk_message
    # This function does not modify state, so it doesn't need the bot_state object.
    # example_users = bot_state.all_list # Send to all users
    # example_message = "Hello from the refactored bot!"
    # send_bulk_message(api, example_message, example_users)
