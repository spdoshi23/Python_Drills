class Camera:
    def take_photo(self):
        print("Taking a photo...")

class Phone:
    def make_call(self):
        print("Making a phone call...")

class Smartphone(Camera, Phone):
    def browse_internet(self):
        print("Browsing the internet...")

s = Smartphone()
s.take_photo()
s.make_call()
s.browse_internet()


