def mark_profile(**Kwargs):
    """Display the mark profile of a student."""
    for key, value in Kwargs.items():
        print(f"{key}: {value}")
    return 3

mark_profile(name="sara", city="Multan", course="Python")