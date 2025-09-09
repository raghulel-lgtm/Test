# main.py
 
from datetime import date
 
def feature_a():
    today = date.today().strftime("%Y-%m-%d")
    return f"Feature A: Hello! Today's date is {today}"
  
def feature_b(text):
    reversed_text = text[::-1]
    return f"Feature B: {reversed_text.upper()}"
  
if __name__ == "__main__":
    print(feature_a())
    print(feature_b("Python"))
