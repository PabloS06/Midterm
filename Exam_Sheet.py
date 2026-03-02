# Question 1
def days_passed(birthday, current_year):
    """
    Returns the number of days between the birth year and the current year,
    counting only full years. Birthday format: "DD-MM-YYYY".
    """

    parts = birthday.split("-")
    birth_year = int(parts[2])

    days = 0

    for year in range(birth_year + 1, current_year):
        days += 365

        # leap year check
        if year % 400 == 0:
            days += 1
        elif year % 4 == 0 and year % 100 != 0:
            days += 1

    return days


print(days_passed("05-01-2006", 2026))

# Question 2
import datetime

a = 3
b = 4
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "abc" * (c // 3)
print(d)


# Question 3
def is_valid_url(url):
    """
    Returns True if the URL starts with http:// or https://
    and contains a dot in the domain.
    """
    if " " in url:
        return False

    if url.startswith("http://"):
        rest = url[7:]
    elif url.startswith("https://"):
        rest = url[8:]
    else:
        return False

    domain = rest.split("/")[0]

    if domain == "":
        return False
    if "." not in domain:
        return False

    return True


print(is_valid_url("https://github.com/PabloS06?tab=repositories"))

# Question 4 - written a response on the exam itself
# list is mutable
lst = [1, 3, 5]
lst[0] = 99
print(lst)

# string is immutable
s = "bob"
# s[0] = "b"    # would crash

# Question 5
def longest_c_word(filename):
    """
    Returns the longest word in the file that starts with 'c'.
    """

    longest = ""

    with open(filename, "r") as f:
        for line in f:
            line = line.lower()

            # remove simple punctuation
            for p in ",.!?;:":
                line = line.replace(p, "")

            words = line.split()

            for word in words:
                if word.startswith("c") and len(word) > len(longest):
                    longest = word

    return longest


print(longest_c_word("book.txt"))


# Question 6
def palindrome(num): # we are answering with numbers so replace word with num !!!
    s = str(num)

    if s == s[::-1]:
        return True
    else:
        return False

print(palindrome("680092375725586507000705685527573290086"))
print(palindrome("6892149109325320763773670235239019412986"))
print(palindrome("1414884937242655719669145562427394884141"))
print(palindrome("9847255590886266818998186626880955527489"))

# Question 7



# Question 8
a = 16
a = a // 2 # = 8
print(a**2) # = 64
a = a + 11 # = 19
print(a+1) # 20
a = a - 3

print(a)

# Question 9
print((2+3)*6/2 and 18.0)

# Question 10
import random

# create empty list
random_numbers = []

# will GENERATE 10 random numbers between 1 and 100
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# go through the list and modify values
for i in range(len(random_numbers)):

    # if number is greater than 50,
    # replace it with a random number between 20 and 30
    if random_numbers[i] > 50:
        random_numbers[i] = random.randint(20, 30)

    # if number is lower than 50,
    # replace it with "XX"
    elif random_numbers[i] < 50:
        random_numbers[i] = "XX"

print(random_numbers)


