# exception = an event that interrupts the flow of a program (zerodivisionerror, typeerror,valueerror)
# 1.try 2.except 3.finally
# 1/0
# 1+ "2" typeError
# int("pizza") valueError

try:
    number = int(input("ENter a number:"))
    print(1 / number)

except ZeroDivisionError:
    print("you cannot divide by zero idiot")
except ValueError:
    print("Only number please")
except Exception:
    print("Please enter a valid number not zero ")
finally:
    print("do some cleanup here")
