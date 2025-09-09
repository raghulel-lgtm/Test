# main.py
 
def feature_a():
    return "Feature A: Hello, World!"
 
def feature_b(text):
    reversed_text = text[::-1]
    return f"Feature B: {reversed_text.upper()}"
  
if __name__ == "__main__":
    print(feature_a())
    print(feature_b("Python"))
