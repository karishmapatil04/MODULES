# ── FILE HANDLING — My Bucket List ───────────────────────────────────────────
# Topics: open() | file modes r/w/a | read() | readlines() | write() | close()


# ── PART 1: Write your bucket list to a file ─────────────────────────────────
# 'w' mode creates the file if it does not exist.
# If the file already exists, 'w' wipes the old content and starts fresh.
file = open(r"C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-49\sample.txt", "w")
file.write("1. Visit the Eiffel Tower\n")
file.write("2. Learn to play the guitar\n")
file.write("3. Code my own game\n")
file.close()                            # always close after writing
print("Bucket list saved to sample.txt!")


# ── PART 2: Read the full file ────────────────────────────────────────────────
# 'r' mode opens the file for reading only.
# read() returns the entire content as one big string.
file = open(r"C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-49\sample.txt", "r")
content = file.read()
print("\n=== My Bucket List ===")
print(content)
file.close()


# ── PART 3: Count the items ───────────────────────────────────────────────────
# readlines() returns a list — one item per line.
# len() counts how many lines (items) are in the file.
file = open(r"C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-49\sample.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items on your bucket list.")
file.close()


# ── PART 4: Add more items — append mode ─────────────────────────────────────
# 'a' mode opens the file and moves to the END.
# write() now adds new content AFTER the existing content — nothing is deleted.
file = open(r"C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-49\sample.txt", "a")
file.write("4. Travel to Japan\n")
file.write("5. Run a 5K marathon\n")
file.close()
print("\n2 more items added!")


# ── PART 5: Read the updated file ────────────────────────────────────────────
# Open in 'r' mode again to confirm the new items are saved.
file = open(r"C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-49\sample.txt", "r")
print("\n=== Updated Bucket List ===")
print(file.read())
file.close()
