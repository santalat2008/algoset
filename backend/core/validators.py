import re

from rest_framework import serializers

USERNAME_MIN, USERNAME_MAX = 3, 30
# Latin letters, digits, "_", "." and "-"; starts and ends with a letter or digit.
USERNAME_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9])?$")
RESERVED_USERNAMES = {
    "admin", "administrator", "root", "superadmin", "system", "support", "moderator",
    "algoset", "algoset-content", "api", "staff", "null", "undefined", "anonymous",
}
USERNAME_RULES = (
    f"{USERNAME_MIN}-{USERNAME_MAX} ta belgi: lotin harflari, raqamlar, \"_\", \".\" yoki \"-\"; "
    "bo'sh joysiz, harf yoki raqam bilan boshlanib tugashi kerak."
)


def validate_username(value: str, user_model, exclude_id=None) -> str:
    """Shared username rules for sign-up and admin edits. Returns the cleaned name."""
    name = (value or "").strip()
    if not name:
        raise serializers.ValidationError("Foydalanuvchi nomi (username) kiritilishi shart.")
    if any(ch.isspace() for ch in name):
        raise serializers.ValidationError("Foydalanuvchi nomida bo'sh joy bo'lmasligi kerak. " + USERNAME_RULES)
    if not (USERNAME_MIN <= len(name) <= USERNAME_MAX) or not USERNAME_RE.match(name):
        raise serializers.ValidationError("Foydalanuvchi nomi noto'g'ri: " + USERNAME_RULES)
    if name.lower() in RESERVED_USERNAMES:
        raise serializers.ValidationError("Bu foydalanuvchi nomi band qilingan. Boshqa nom tanlang.")
    taken = user_model.objects.filter(username__iexact=name)
    if exclude_id is not None:
        taken = taken.exclude(id=exclude_id)
    if taken.exists():
        raise serializers.ValidationError("Ushbu foydalanuvchi nomi allaqachon band. Boshqa nom tanlang.")
    return name
