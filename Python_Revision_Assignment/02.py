def format_name(name):
    words=name.split()
    full_name=" ".join(words).title()
    initials=".".join(word[0].upper() for word in words)+"."
    return full_name,initials

print(format_name("ali reza mohammad"))