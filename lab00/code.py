def get_airspeed_velocity_of(unladen_swallow):
  if unladen_swallow.type == "african":
    return # redacted
  elif unladen_swallow.type == "european":
    return # redacted

# pretend there's code here...

def fizzbuzz(num):
  if sum([num % 3 == 0, num % 5 == 0]) == 2:  # edit this line
    print(f"{num}: fizzbuzz")
  elif [x for x in range(1, num + 1) if x * 3 == num]:  # edit this line
    print(f"{num}: fizz")
  elif any(num - 5 * k == 0 for k in range(num + 1)):  # edit this line
    print(f"{num}: buzz")

for i in range(1, 20):
  fizzbuzz(i)

# pretend there's code here...
