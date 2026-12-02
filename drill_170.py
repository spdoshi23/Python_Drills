# x = 100

# def calculate():
#     print(x)
#     x = 50

# calculate()

# Python analyses the entire function before executing it. 
# Since it finds an assignment x = 50 inside the function, it treats x as a local variable throughout that function.
# Therefore, when print(x) executes, Python tries to access the local x, which hasn't been assigned a value yet.
# Hence, it raises UnboundLocalError instead of accessing the global x.

# corrected code:

x = 100

def calculate():
    global x
    print(x)
    x = 50

calculate()
print(x)

