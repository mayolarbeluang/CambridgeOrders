from enum import Enum

class UserType(Enum):
    NEW_STATE = "new_state"
    NEW_NONSTATE = "new_nonstate"
    EXISTING_STATE = "existing_state"
    EXISTING_NONSTATE = "existing_nonstate"
