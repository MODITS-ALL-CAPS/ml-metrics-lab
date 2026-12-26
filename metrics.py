#  test accuracy of the model
def accuracy(tpositive,tnegative,fpositive,fnegative):
    try:
        total=tpositive+tnegative+fpositive+fnegative
        return float((tpositive+tnegative)/total)
    except TypeError:
        print("Type a valid number")
    except ZeroDivisionError:
        print("Type a Non-Zero number")

def precision(tpositive,tnegative,fpositive,fnegative):
    try:
        return float((tpositive)/(tpositive+fpositive))
    except TypeError:
            print("Type a valid number")

def recall(tpositive,tnegative,fpositive,fnegative):
    try:
        return float((tpositive)/(tpositive+fnegative))
    except TypeError:
            print("Type a valid number")
    except ZeroDivisionError:
            print("Type a Non-Zero number")

def f1_score(tp,tn,fp,fn):
    try:
        p=precision(tp,tn,fp,fn)
        r=recall(tp,tn,fp,fn)
        return 2 * p * r / (p + r)
    except TypeError:
                 print("Type a valid number")
    except ZeroDivisionError:
                 print("Type a Non-Zero number")

if __name__=="__main__":
    print("Accuracy:",round(accuracy(tpositive=40,tnegative=45,fpositive=5,fnegative=10),ndigits=3))
    print("Precision:",round(precision(tpositive=40,tnegative=45,fpositive=5,fnegative=10),ndigits=3))
    print("Recall:",round(recall(tpositive=40,tnegative=45,fpositive=5,fnegative=10),ndigits=3))
    print("F1 Score:",round(f1_score(tp=40,tn=45,fp=5,fn=10),ndigits=3))

    