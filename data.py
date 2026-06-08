### This code imports the data and creates the data list
import csv
import os

class Row(dict):
    def __getattr__(self, name):
        return self[name]

    def __setattr__(self, name, value):
        self[name] = value

    def toCSV(self, filename):
        file_exists = os.path.exists(filename)
        file_empty = (not file_exists) or os.path.getsize(filename) == 0

        with open(filename, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=self.keys())

            if file_empty:
                writer.writeheader()

            writer.writerow(self)

    def __repr__(self):
        self.toCSV("output.csv")
        return ""


class Data(list):

    def __getattr__(self, name):
        return [row[name] for row in self]

    def formatHeaders(self, L):
        return [h.replace(" ", "_") for h in L]

    
    def __init__(self, inF = None):
        if (inF == None):
            super().__init__([])
            return
        open("output.csv", "w").close()
        with open(inF, newline='') as inFile:
            reader = csv.reader(inFile)
            headers = next(reader)
            L = [self.formatHeaders(headers)] + list(reader)
            c = []
            for i in range(1,len(L)):
                d = Row()
                for j in range(len(L[0])):
                    d[L[0][j]] = self.convert(L[i][j])
                c.append(d)
            super().__init__(c)

    def add(self, other):
        self.append(other)

    def __repr__(self):
        self.toCSV("output.csv")
        return ""

    def toCSV(self, filename):
        if not self:
            return

        headers = list(self[0].keys())

        with open(filename, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(self)

    def convert(self, value):
        value = value.strip()

        if value.lower() == "true":
            return True

        if value.lower() == "false":
            return False

        try:
            return int(value)
        except ValueError:
            pass

        try:
            return float(value)
        except ValueError:
            pass

        return value



