# main.py
 
def feature_a():
    return "Feature A: Hello, World!"
 
def feature_b(text):
    return f"Feature B: {text[::-1]}"  # Reverse the input text
  
if __name__ == "__main__":
    print(feature_a())
    print(feature_b("Python"))
