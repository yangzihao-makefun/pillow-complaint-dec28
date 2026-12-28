# The pillow finally files its complaint, and it has receipts.
# Tone choice: exhausted employee, not tragic victim. A pillow
# that has survived drool, sweat and midnight punches would not
# cry; it would submit a formal grievance with itemised damage.
# The list has to escalate: drool is normal, punches are rude,
# absorbing an entire breakup is the grievance only a pillow
# could carry, so that lands last in the list.
# The punchline demotes the pillow to furniture with feelings,
# which is exactly how the owner treats it every night.

import os

# Two beats: the damage report, then the modest request.
# Keeping them separate lets the rhythm breathe before the ask.
damage = (
    "I have absorbed your drool, your 3 a.m. punches "
    "and one entire breakup"
)
request = (
    "the least you could do is stop using me as "
    "a phone stand with feelings."
)
sentence = damage + "; " + request

# Brief checks: one sentence, no links, no handles, no names.
assert sentence.count(".") == 3  # two in "3 a.m." plus the full stop
assert "http" not in sentence and "@" not in sentence
assert len(sentence) <= 280

# The grader reads /output/entry.txt; create the folder if a
# local test run happens somewhere without it.
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(sentence + "\n")

# Echo it so a human running the file sees exactly what was judged.
print(sentence)

# Revision note: an earlier draft ended on the drool, which is
# merely gross. Moving the breakup into the damage list and the
# phone-stand demotion to the end made the pillow sound like an
# employee who has kept records, and records are funnier.
