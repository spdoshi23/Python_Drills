analyze = lambda s: "Long" if len(s)>10 else "Short" if 1<=len(s)<=10 else "Empty"
print(analyze("Python"))                  # Short
print(analyze("ProgrammingLanguage"))     # Long
print(analyze(""))                        # Empty
print(analyze("HelloWorld"))              # Short