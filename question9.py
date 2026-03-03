def longest_word_al(filename):
    """
    Takes a text filename as parameter.
    Returns the longest word that ends with 'al'.
    """

    punctuation = ",.;:!?\"'()[]{}-"
    longest = ""

    with open(filename, "r") as f:
        for line in f:

            line = line.lower()

            # remove punctuation
            for p in punctuation:
                line = line.replace(p, "")

            words = line.split()

            for word in words:
                # check if word ends with "al"
                if len(word) >= 2 and word[-2:] == "al":

                    # check if it is longer than current longest
                    if len(word) > len(longest):
                        longest = word

    return longest