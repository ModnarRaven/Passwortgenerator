import secrets
import string


AMBIGUOUS_CHARACTERS = frozenset("Il1O0o")


def _character_pool(
    *,
    include_lowercase: bool,
    include_uppercase: bool,
    include_digits: bool,
    include_symbols: bool,
    exclude_ambiguous: bool,
) -> tuple[str, ...]:
    groups = []

    if include_lowercase:
        groups.append(string.ascii_lowercase)
    if include_uppercase:
        groups.append(string.ascii_uppercase)
    if include_digits:
        groups.append(string.digits)
    if include_symbols:
        groups.append(string.punctuation)

    if not groups:
        raise ValueError("Mindestens eine Zeichenkategorie muss aktiviert sein.")

    if exclude_ambiguous:
        groups = [
            "".join(
                character
                for character in group
                if character not in AMBIGUOUS_CHARACTERS
            )
            for group in groups
        ]

    if any(not group for group in groups):
        raise ValueError("Die gewählten Optionen ergeben keine verwendbaren Zeichen.")

    return tuple(groups)


def generate_password(
    length: int = 16,
    *,
    include_lowercase: bool = True,
    include_uppercase: bool = True,
    include_digits: bool = True,
    include_symbols: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """Erzeugt ein Passwort mit mindestens einem Zeichen je gewählter Kategorie."""
    groups = _character_pool(
        include_lowercase=include_lowercase,
        include_uppercase=include_uppercase,
        include_digits=include_digits,
        include_symbols=include_symbols,
        exclude_ambiguous=exclude_ambiguous,
    )

    if length < len(groups):
        raise ValueError(
            f"Die Länge muss mindestens {len(groups)} betragen "
            "um alle gewählten Zeichenkategorien zu enthalten."
        )

    characters = [secrets.choice(group) for group in groups]
    all_characters = "".join(groups)
    characters.extend(secrets.choice(all_characters) for _ in range(length - len(groups)))

    for index in range(len(characters) - 1, 0, -1):
        swap_index = secrets.randbelow(index + 1)
        characters[index], characters[swap_index] = (
            characters[swap_index],
            characters[index],
        )

    return "".join(characters)

