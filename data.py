# This file now imports configuration from config.py to keep secrets separate.
from config import LOGIN_ID, PASS_ID, GROUP_TOKEN, USER_TOKEN, ACCESS_TOKEN, GROUP_ID

# For compatibility with the old variable names used in the project
login_id = LOGIN_ID
pass_id = PASS_ID
token = GROUP_TOKEN
token_user = USER_TOKEN
a_token = ACCESS_TOKEN
group_id = GROUP_ID
