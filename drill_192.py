prices = [120, 250, 399, 500, 750]

after_gst = list(map(lambda k: k + 0.18*k, prices))
print(after_gst)


