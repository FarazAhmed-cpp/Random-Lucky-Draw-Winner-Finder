import random

tickets = [
    48291, 73604, 19582, 86417, 32059,
    57183, 94826, 20371, 61549, 78230,
    43916, 85702, 16493, 69028, 31576,
    92451, 50837, 27164, 84390, 19635,
    75281, 46029, 81753, 39406, 62815,
    10594, 97320, 54618, 38247, 71905
]

n = int(input("How many Tickets you want: "))

selected_tickets = random.sample(tickets, n)

i = 1

while i <= n:
    print("Winner", i, ":", selected_tickets[i-1])
    i = i + 1