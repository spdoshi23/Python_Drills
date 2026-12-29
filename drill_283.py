class Plugin:
    def __init__(self, plugin_name):
        self.plugin_name = plugin_name
        self.is_enabled = True
    def enable(self):
        self.is_enabled = True
    def disable(self):
        self.is_enabled = False
    def execute(self): 
        print("Generic plugin executed")

class ImagePlugin(Plugin):
    def __init__(self, plugin_name, image_format):
        super().__init__(plugin_name)
        self.image_format = image_format
    def execute(self):
        if not self.is_enabled:
            print("Plugin is disabled")
        else:
            print(f"Processing image in {self.image_format} format")

class BackupPlugin(Plugin):
    def __init__(self, plugin_name, backup_location):
        super().__init__(plugin_name)
        self.backup_location = backup_location
    def execute(self):
        if not self.is_enabled:
            print("Plugin is disabled")
        else:
            print(f"Creating backup at {self.backup_location}")    


image = ImagePlugin("Image Processor", "PNG")
backup = BackupPlugin("Backup Manager", "D:/Backups")

image.execute()
image.disable()
image.execute()
image.enable()
image.execute()

backup.execute()
backup.disable()
backup.execute()







