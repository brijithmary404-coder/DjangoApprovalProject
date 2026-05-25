target_number = 50
low = 1
high = 100
guess = 0
while guess != target_number:
    guess = (low + high)//2
print(f"guessing {guess}...")
if guess < target_number:
    print("too low")
    low = guess + 1
elif guess > target_number:
    print("too high")
    high = guess - 1
else:
    print("correct")
