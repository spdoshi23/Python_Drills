class Camera:
    def take_photo(self):
        print("Taking a photo")

class MusicPlayer:
    def play_music(self):
        print("Playing music")

class Smartphone(Camera, MusicPlayer):
    def use_features(self):
        super().take_photo()
        super().play_music()

phone = Smartphone()
phone.use_features()




