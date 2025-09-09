# main.py
 
from datetime import date
 
def feature_a():
    today = date.today().strftime("%Y-%m-%d")
    return f"Feature A: Hello! Today's date is {today}"
  
def feature_b(text):
    return f"Feature B: {text[::-1]}"  # Reverse the input text
  
if __name__ == "__main__":
    print(feature_a())
    print(feature_b("Python"))
