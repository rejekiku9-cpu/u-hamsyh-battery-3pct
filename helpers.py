LINE = "You spent my last 3% googling 'is 3% enough to get home.' It wasn't. It also wasn't enough to forget."

def validate(line):
    if not line or line.strip().isspace():
        return (False, "Only whitespace")
    try:
        line.encode('utf-8')
    except UnicodeEncodeError:
        return (False, "Not UTF-8 encodable")
    stripped = line.strip()
    if len(stripped) < 1 or len(stripped) > 200:
        return (False, "Length not 1-200 chars after strip")
    words = stripped.split()
    if len(words) < 1 or len(words) > 25:
        return (False, "Word count not 1-25")
    return (True, "Valid")