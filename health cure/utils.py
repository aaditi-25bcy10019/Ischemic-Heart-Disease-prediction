def normalize_minutes(x):
    """
    Ensures weekly active minutes stay within realistic limits.
    """
    if x < 0:
        return 0
    if x > 3000:
        return 3000
    return x

def encode_sex(sex):
    """
    Converts 'Male'/'Female' to numerical format.
    """
    return 1 if sex == "Male" else 0