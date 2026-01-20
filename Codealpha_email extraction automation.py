# Task 3: Email Extraction Automation

import re

# Input and output file names
input_file = "input.txt"
output_file = "emails.txt"

# Read the content from input file
with open(input_file, "r") as file:
    content = file.read()

# Regular expression to find email addresses
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

# Write extracted emails to output file
with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Email extraction completed.")
print("Extracted emails are saved in emails.txt")
