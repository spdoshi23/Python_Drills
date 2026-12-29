class Camera:
    def __init__(self, resolution):
        self.resolution = resolution
    def take_photo(self):
        print(f"Resolution: {self.resolution}")

class MusicPlayer:
    def __init__(self, speaker):
        self.speaker = speaker
    def play_music(self):
        print(f"Speaker: {self.speaker}")
        
class GPS:
    def __init__(self, gps_version):
        self.gps_version = gps_version
    def navigate(self):
        print(f"GPS Version: {self.gps_version}")

class Smartphone(Camera, MusicPlayer, GPS):
    def __init__(self, resolution, speaker, gps_version):
        Camera.__init__(self, resolution)
        MusicPlayer.__init__(self, speaker)
        GPS.__init__(self,gps_version)
    def show_specs(self):
        print("Smartphone Specifications:")
        self.take_photo()
        self.play_music()
        self.navigate()


phone = Smartphone("108 MP", "Dolby Atmos", "GPS 5.0")

phone.show_specs()


