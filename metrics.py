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
    except ZeroDivisionError:
            print("Type a Non-Zero number")

def recall(tpositive,tnegative,fpositive,fnegative):
    try:
        return float((tpositive)/(tpositive+fnegative))
    except TypeError:
            print("Type a valid number")
    except ZeroDivisionError:
            print("Type a Non-Zero number")

def f1_score(tp,tn,fp,fn):
    try:
        return float(
              2*(
                (precision(tp,tn,fp,fn)*recall(tp,tn,fp,fn))/(precision(tp,tn,fp,fn)+recall(tp,tn,fp,fn))
               )
              )
    except TypeError:
                 print("Type a valid number")
    except ZeroDivisionError:
                 print("Type a Non-Zero number")

if __name__=="__main__":
    print("Accuracy:",round(accuracy(40,45,5,10),ndigits=3))
    print("Precision:",round(precision(40,45,5,10),ndigits=3))
    print("Recall:",round(recall(40,45,5,10),ndigits=3))
    print("F1 Score:",round(f1_score(40,45,5,10),ndigits=3))

    