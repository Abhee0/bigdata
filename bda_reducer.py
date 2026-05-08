import sys

current_word = None
current_count = 0
word = None

# Read mapper output
for line in sys.stdin:

    line = line.strip()

    try:
        word, count = line.split('\t', 1)
        count = int(count)

    except ValueError:
        continue

    # If same word appears again
    if current_word == word:
        current_count += count

    else:
        # Print previous word count
        if current_word:
            print(f"{current_word}\t{current_count}")

        current_count = count
        current_word = word

# Print final word count
if current_word == word:
    print(f"{current_word}\t{current_count}")