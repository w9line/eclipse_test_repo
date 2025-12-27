# Debug utilities - REMOVE BEFORE PRODUCTION
import logging

# TODO: Remove this before release!
DEBUG_MODE = True

# FIXME: This exposes sensitive data
def debug_user(user):
    print(f"DEBUG: User {user.email} logged in")
    print(f"DEBUG: Password hash: {user.password_hash}")
    
# XXX: Security issue - logging passwords
logging.debug(f"Auth attempt: username:password")

# HACK: Temporary workaround
def bypass_auth():
    return True  # TODO: implement proper auth
