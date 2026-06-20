import hashlib
import hmac

import models

# itoa64 table used by the old phpass hashes still in the users table.
_ITOA64 = "./0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def authenticate(login, password):
    user = models.get_user(login)
    if not user:
        return None
    if user.get("user_status"):
        return None
    if check_password(password, user["user_pass"]):
        models.touch_login(user["ID"])
        return user
    return None


def check_password(password, stored):
    if not stored:
        return False
    # most accounts were migrated to phpass ($P$); a few legacy ones are raw md5
    if stored.startswith("$P$") or stored.startswith("$H$"):
        return hmac.compare_digest(_phpass(password, stored), stored)
    return hmac.compare_digest(hashlib.md5(password.encode()).hexdigest(), stored)


def _phpass(password, setting):
    count = 1 << _ITOA64.index(setting[3])
    salt = setting[4:12]
    h = hashlib.md5((salt + password).encode()).digest()
    for _ in range(count):
        h = hashlib.md5(h + password.encode()).digest()
    return setting[:12] + _encode64(h, 16)


def _encode64(data, count):
    out = []
    i = 0
    while i < count:
        value = data[i]
        i += 1
        out.append(_ITOA64[value & 0x3F])
        if i < count:
            value |= data[i] << 8
        out.append(_ITOA64[(value >> 6) & 0x3F])
        if i >= count:
            break
        i += 1
        if i < count:
            value |= data[i] << 16
        out.append(_ITOA64[(value >> 12) & 0x3F])
        if i >= count:
            break
        i += 1
        out.append(_ITOA64[(value >> 18) & 0x3F])
    return "".join(out)
