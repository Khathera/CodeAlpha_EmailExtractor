import re

print("Email Extractor Script")

# read text from input.txt
with open("input.txt", "r") as file:
    text = file.read()

print("File loaded successfully.")


# find all email addresses using regex
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

print("\nEmails found:")
for email in emails:
    print(email)


# save emails to a new file
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("\nEmails saved to emails.txt")
