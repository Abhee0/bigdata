import sys
import re

# Read input line by line
for line in sys.stdin:

    # Convert to lowercase and remove spaces
    line = line.lower().strip()

    # Extract words using regex
    words = re.findall(r'\w+', line)

    # Emit each word with count 1
    for word in words:
        print(f"{word}\t1")