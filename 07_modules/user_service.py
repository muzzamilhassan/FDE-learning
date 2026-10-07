"""TOPIC: The user_service module
=====================================================================
SCENARIO
--------
Your app needs ONE place that knows the signed-up users. Other
files do not build their own secret user lists; they import
UserService and ask it to add or list users.

TOPIC
-----
- A module can hold a class, not just functions - importing works
  exactly the same way.
- self._users: the underscore means "internal, please do not touch
  from outside" (a polite convention, not enforced).
- get_users returns a COPY of the list, so callers can change
  their copy without corrupting the service's real data.

Questions live in main.py - run: cd 07_modules && python main.py
Answers: answers/07_modules.py
=====================================================================
"""

# ------------------------------------------------------------------
# MODULE CODE (other files import this)
# ------------------------------------------------------------------

class UserService:
    def __init__(self):
        self._users = []                 # internal state

    def add_user(self, name):
        # add a user; a duplicate adds nothing and returns False
        if name in self._users:
            return False
        self._users.append(name)
        return True

    def get_users(self):
        # list(...) makes a copy - caller changes never leak back in
        return list(self._users)


# ------------------------------------------------------------------
# SELF-TEST - runs only via "python user_service.py", never on import
# ------------------------------------------------------------------

if __name__ == "__main__":
    print("Running user_service self-tests...")
    service = UserService()
    assert service.add_user("Alice") is True
    assert service.add_user("Alice") is False    # duplicate rejected
    assert service.get_users() == ["Alice"]
    print("All user_service tests passed.")
