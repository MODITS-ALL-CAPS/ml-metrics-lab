#  test accuracy of the model
def accuracy(tpositive,tnegative,fpositive,fnegative):
    try:
        total=tpositive+tnegative+fpositive+fnegative
        return float((tpositive+tnegative)/total)
    except TypeError:
        print("Type a valid number")
    except ZeroDivisionError:
        print("Type a Non-Zero number")

 
print(accuracy(40,45,5,10))