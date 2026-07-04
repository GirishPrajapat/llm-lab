from chat import classify

test_cases= [
    ("Yes! Lets move forward.", "INTERESTED"),
    ("Please remove me from your mailing list.", "UNSUBSCRIBE"),
    ("I'm out of office until August 10th.", "OUT_OF_OFFICE"),
    ("No thanks, not for us.", "NOT_INTERESTED"),
    ("Can you send more details on pricing?", "FOLLOW_UP"),
]

correct = 0

for email, expected in test_cases:
    result = classify(email)
    if result == expected:
        correct += 1
        print(f"PASS | {expected}")
    else:
        print(f"FAIL | expected {expected} but got {result} <- {email}")