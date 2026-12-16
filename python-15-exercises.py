#ex1

balance = 20000
fare = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

start_balance = balance
completed_trips = 0

for trip in trips:
    if balance >= fare:
        balance = balance - fare
        completed_trips = completed_trips + 1
        print(f"{trip}: -{fare}, balance {balance}")
    else:
        print(f"Warning: not enough balance for {trip}")

spent = start_balance - balance
print(f"End of day. Trips: {completed_trips}, spent: {spent} so'm")


#ex2
print()  # Moves to a new line after the loop finishes

scores = [78, 45, 92, 61, 38, 85, 70]
pass_mark = 60

passed = 0
failed = 0
highest = scores[0]
total = 0

for score in scores:
    if score >= pass_mark:
        passed = passed + 1
    else:
        failed = failed + 1

    if score > highest:
        highest = score

    total = total + score

average = round(total / len(scores), 1)

print(f"Passed: {passed}, Failed: {failed}")
print(f"Highest score: {highest}")
print(f"Average: {average}")

#exr3
print()  # Moves to a new line after the loop finishes

products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]

total = 0
max_price = prices[0]
most_expensive = products[0]
cheap_items = []

for i in range(len(products)):
    item = products[i]
    price = prices[i]

    print(f"{item} - {price}")
    total = total + price

    if price > max_price:
        max_price = price
        most_expensive = item

    if price < 20000:
        cheap_items.append(item)

print(f"Total: {total} so'm")
print(f"Most expensive: {most_expensive}")
print("Under 20000:", ", ".join(cheap_items))


#exr4
print()  # Moves to a new line after the loop finishes
passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for pw in passwords:
    digits = ""
    uppers = ""

    for ch in pw:
        if ch.isdigit():
            digits = digits + ch
        if ch.isupper():
            uppers = uppers + ch

    if len(pw) < 8:
        print(f"{pw} -> WEAK (shorter than 8)")
    elif len(digits) == 0:
        print(f"{pw} -> WEAK (no digit)")
    elif len(uppers) == 0:
        print(f"{pw} -> WEAK (no uppercase letter)")
    else:
        print(f"{pw} -> STRONG")

#exr5
print()  # Moves to a new line after the loop finishes
temps = [-2, 1, 4, 3, -1, 0, 5]

warmest_temp = temps[0]
warmest_day = 1

coldest_temp = temps[0]
coldest_day = 1

below_zero = 0
above_zero = []
day = 0

for t in temps:
    day = day + 1

    if t > warmest_temp:
        warmest_temp = t
        warmest_day = day

    if t < coldest_temp:
        coldest_temp = t
        coldest_day = day

    if t <= 0:
        below_zero = below_zero + 1

    if t > 0:
        above_zero.append(t)

print(f"Warmest: day {warmest_day} ({warmest_temp}°C), Coldest: day {coldest_day} ({coldest_temp}°C)")
print(f"Days below zero: {below_zero}")
print(f"Above zero: {above_zero}")

#exr6
print()  # Moves to a new line after the loop finishes
# ex 6
contacts = {
    "Aziz": "+998901112233",
    "Malika": "+998935554411"
}

def add_contact(name, number):
    contacts[name] = number
    print(f"Added: {name}")

def find_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name}: Not found")

def show_all():
    print(f"--- All contacts ({len(contacts)}) ---")
    for name in contacts:
        print(f"{name}: {contacts[name]}")

add_contact("Dilshod", "+998977778899")
find_contact("Malika")
find_contact("Javlon")
show_all()

print()  # Moves to a new line after the loop finishes

# ex 7
def convert(amount_usd, rate):
    return amount_usd * rate

def convert_back(amount_uzs, rate):
    return amount_uzs / rate

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, usd in customers:
    uzs = convert(usd, rate)
    print(f"{name}: {usd} USD = {uzs} so'm")

print()  # Moves to a new line after the loop finishes

# ex 8
words = {
    "olma": "apple",
    "kitob": "book",
    "quyosh": "sun",
    "daryo": "river"
}

answers = {
    "olma": "apple",
    "kitob": "notebook",
    "quyosh": "sun",
    "daryo": "sea"
}

correct_count = 0
total_words = len(words)

for uz_word in words:
    correct_ans = words[uz_word]
    user_ans = answers[uz_word]

    if user_ans == correct_ans:
        correct_count = correct_count + 1
        print(f"{uz_word} -> {user_ans} ✓")
    else:
        print(f"{uz_word} -> {user_ans} ✗ (correct: {correct_ans})")

percent = int((correct_count / total_words) * 100)
print(f"Score: {correct_count}/{total_words} ({percent}%)")

print()  # Moves to a new line after the loop finishes

# ex 9
menu = {
    "osh": 35000,
    "lagman": 32000,
    "somsa": 8000,
    "choy": 3000,
    "kola": 10000
}

order = {
    "osh": 2,
    "somsa": 4,
    "choy": 3
}

def bill(menu, order):
    subtotal = 0

    for item in order:
        qty = order[item]
        if item in menu:
            price = menu[item]
            line_total = price * qty
            subtotal = subtotal + line_total
            print(f"{item} x{qty} = {line_total}")
        else:
            print(f"Sorry, '{item}' is not on the menu.")

    service = int(subtotal * 0.10)
    total = subtotal + service

    print(f"Subtotal: {subtotal}")
    print(f"Service 10%: {service}")
    print(f"TOTAL: {total} so'm")

bill(menu, order)

print()  # Moves to a new line after the loop finishes

# ex 10
attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1]
}

perfect_students = []

for name in attendance:
    records = attendance[name]
    present = 0

    for status in records:
        if status == 1:
            present = present + 1

    percent = int((present / len(records)) * 100)

    if percent < 80:
        print(f"{name}: {percent}% WARNING")
    else:
        print(f"{name}: {percent}%")

    if present == len(records):
        perfect_students.append(name)

print("Perfect attendance:", ", ".join(perfect_students))

print()  # Moves to a new line after the loop finishes

# ex 11
def analyze(text):
    words = text.lower().split()
    word_count = len(words)

    longest = words[0]
    counts = {}

    for w in words:
        if len(w) > len(longest):
            longest = w

        if w in counts:
            counts[w] = counts[w] + 1
        else:
            counts[w] = 1

    print(f"Words: {word_count}")
    print(f"Longest word: {longest}")
    print(f"Counts: {counts}")

analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")

print()  # Moves to a new line after the loop finishes

# ex 12
def fare(km, minutes, is_night):
    price = 5000 + (2000 * km) + (300 * minutes)
    if is_night:
        price = price * 1.5
    rounded = int(round(price / 100) * 100)
    return rounded

rides = [
    (1, 7, 18, False, "day"),
    (2, 12, 25, True, "night"),
    (3, 3, 9, False, "day")
]

for num, km, mins, night_flag, time_label in rides:
    cost = fare(km, mins, night_flag)
    print(f"Ride {num}: {km} km, {mins} min, {time_label} -> {cost} so'm")

print()  # Moves to a new line after the loop finishes

# ex 13
results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2)
]

points = {}

for home, away, h_goals, a_goals in results:
    if home not in points:
        points[home] = 0
    if away not in points:
        points[away] = 0

    if h_goals > a_goals:
        points[home] = points[home] + 3
    elif a_goals > h_goals:
        points[away] = points[away] + 3
    else:
        points[home] = points[home] + 1
        points[away] = points[away] + 1

remaining = dict(points)
rank = 1

while len(remaining) > 0:
    best_team = ""
    best_pts = -1

    for team in remaining:
        if remaining[team] > best_pts:
            best_pts = remaining[team]
            best_team = team

    if best_pts == 1:
        label = "pt"
    else:
        label = "pts"

    print(f"{rank}. {best_team} - {best_pts} {label}")
    rank = rank + 1
    del remaining[best_team]

print()  # Moves to a new line after the loop finishes

# ex 14
questions = [
    {
        "q": "Capital of Uzbekistan?",
        "options": ["Samarkand", "Tashkent", "Bukhara"],
        "correct": 1
    },
    {
        "q": "2 + 2 * 2 = ?",
        "options": ["6", "8", "10"],
        "correct": 0
    },
    {
        "q": "Largest planet?",
        "options": ["Mars", "Jupiter", "Saturn"],
        "correct": 1
    },
    {
        "q": "Year Amir Temur was born?",
        "options": ["1336", "1370", "1405"],
        "correct": 0
    }
]

def play(questions, answers):
    score = 0
    total = len(questions)

    for i in range(total):
        q_item = questions[i]
        chosen_idx = answers[i]
        correct_idx = q_item["correct"]

        chosen_text = q_item["options"][chosen_idx]
        correct_text = q_item["options"][correct_idx]

        if chosen_idx == correct_idx:
            score = score + 1
            print(f"Q{i + 1}: {q_item['q']} -> {chosen_text} ✓")
        else:
            print(f"Q{i + 1}: {q_item['q']} -> {chosen_text} ✗ (correct: {correct_text})")

    percent = int((score / total) * 100)

    if percent == 100:
        verdict = "Champion!"
    elif percent >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{total} ({percent}%) - {verdict}")

player_answers = [1, 1, 1, 0]
play(questions, player_answers)

print()  # Moves to a new line after the loop finishes

# ex 15
stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(name, qty):
    current_qty = stock[name]["qty"]
    if current_qty >= qty:
        stock[name]["qty"] = current_qty - qty
        print(f"Sold {qty} {name}")
    else:
        print(f"Cannot sell {qty} {name} - only {current_qty} left")

def restock(name, qty):
    stock[name]["qty"] = stock[name]["qty"] + qty
    print(f"Restocked {name} +{qty}")

def report():
    print("--- INVENTORY ---")
    total_value = 0

    for name in stock:
        price = stock[name]["price"]
        qty = stock[name]["qty"]
        item_value = price * qty
        total_value = total_value + item_value

        if qty == 0:
            print(f"{name}: {qty} pcs x {price} = {item_value} OUT OF STOCK")
        else:
            print(f"{name}: {qty} pcs x {price} = {item_value}")

    print(f"Total value: {total_value} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()