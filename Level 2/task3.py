def text(inptext):

    total_characters = len(inptext)

    words = inptext.split()
    total_words = len(words)

    print(f"  Total Characters : {total_characters}")
    print(f"  Total Words      : {total_words}")

inp = input("Enter Text to analyze: ")
text(inp)