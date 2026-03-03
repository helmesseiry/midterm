def is_valid_url(url):
    """
    Returns True if url looks valid, otherwise False
    """

    # must start with http:// or https://
    if url.find("http://") == 0:
        scheme_length = len("http://")
    elif url.find("https://") == 0:
        scheme_length = len("https://")
    else:
        return False

    # extract everything after the scheme
    rest = url[scheme_length:]

    # host must not be empty
    if rest == "":
        return False

    # host must contain at least one dot
    if "." not in rest:
        return False

    # no spaces allowed
    if " " in url:
        return False

    return True

# testing to see if correct
print(is_valid_url("https://www.google.com"))  # True
print(is_valid_url("google..com"))              # False