import pandas as pd
from pathlib import Path
import csv
import os

class Sys:
    inventory = []

    def __init__(self, color, price, date_bought, weight, age, id):
        self.id = id
        self.color = color
        self.price = price
        self.date_bought = date_bought
        self.weight = weight
        self.age = age
        self.weight_after_one_yr = None

    def add_item(self):
        all = {
            'id': self.id,
            'date_bought': self.date_bought,
            'weight': self.weight,
            'price': self.price,
            'color': self.color,
            'age': self.age
        }
        Sys.inventory.append(all)
        print("Done updating the inventory.")

    def save_file(self):

        if Path('Inventory.csv').exists() == False:
            file = pd.DataFrame(Sys.inventory)
            file.to_csv('Inventory.csv', index=False)
            print("File saved.")
            os.startfile('D:\\Coding\\Python\\Inventory.csv')
        else:
            file = pd.DataFrame(Sys.inventory)
            file2 = pd.read_csv('Inventory.csv')
            x=pd.concat([file2, file], ignore_index=True)
            x.to_csv('D:\\Coding\\Python\\Inventory.csv', index=False)
            print("Updated!")
            os.startfile('D:\\Coding\\Python\\Inventory.csv')


s = Sys(color='green', price='100000', date_bought='11-10-2025', weight='150', age='2', id='1')
f = Sys(color='black', price='200000', date_bought='11-10-2025', weight='150', age='2', id='2')
g = Sys(color='white', price='200000', date_bought='09-10-2025', weight='170', age='2', id='3')
h = Sys(color='yellow', price='100000', date_bought='07-10-2025', weight='170', age='2', id='4')
s.add_item()
f.add_item()
h.add_item()
s.save_file()

