import csv
import os

class FileHandler:
    def __init__(self, filename):
        self.filename = filename
    def read_file(self):
        try:
            with open(self.filename, "r") as f:
                return f.read()
        except FileNotFoundError:
            return "File not found!"
    def get_extension(self):
        return os.path.splitext(self.filename)[1]

class CSVHandler(FileHandler):
    def __init__(self, filename):
        super().__init__(filename)
    def read_file(self):
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                return list(reader)
        except FileNotFoundError:
            return "File not found!"
    def count_rows(self):
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                return sum(1 for row in reader)
        except FileNotFoundError:
            return "File not found!"

handler = CSVHandler("students.csv")

print(handler.get_extension())
print(handler.read_file())
print(handler.count_rows())










