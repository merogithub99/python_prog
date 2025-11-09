# match case statement(switch): an alternative to using many 'elif' statements execute some code if a value matches a 'case' benefits:cleaner and syntax is more readable

# added in python 3.0


def day_of_week(day):
    if day == 1:
        return "It is sunday"
    elif day == 2:
        return "It is monday"
    elif day == 3:
        return "It is tuesday"
    elif day == 4:
        return "It is wednesday"
    elif day == 5:
        return "It is thursday"
    elif day == 6:
        return "It is friday"
    elif day == 7:
        return "It is saturday"
    else:
        return "not a valid day"


print(day_of_week(1))


# using match case


def day_of_week(day):

    match day:
        case 1:
            return "It is sunday"
        case 2:
            return "It is monday"
        case 3:
            return "It is tuesday"
        case 4:
            return "It is wednesday"
        case 5:
            return "It is thursday"
        case 6:
            return "It is friday"
        case 7:
            return "It is saturday"
        case _:
            return "not a valid day"


print(day_of_week(7))


def is_weekend(day):
    match day:
        case "Saturday" | "Sunday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return False
        case _:
            return False
        
print(is_weekend("Sunday"))
