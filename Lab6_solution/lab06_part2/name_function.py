def formatted_name(first_name, last_name, middle_name=""):
    parts = (first_name.strip(), middle_name.strip(), last_name.strip())
    return " ".join(part for part in parts if part).title()
