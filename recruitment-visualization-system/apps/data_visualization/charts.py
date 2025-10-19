from django.db import models
import matplotlib.pyplot as plt
import pandas as pd
import os

class ChartGenerator:
    def __init__(self, data):
        self.data = data

    def generate_bar_chart(self, x, y, title, xlabel, ylabel, filename):
        plt.figure(figsize=(10, 6))
        plt.bar(self.data[x], self.data[y], color='skyblue')
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join('static', 'charts', filename))
        plt.close()

    def generate_pie_chart(self, labels, sizes, title, filename):
        plt.figure(figsize=(8, 8))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title(title)
        plt.axis('equal')
        plt.savefig(os.path.join('static', 'charts', filename))
        plt.close()

    def generate_line_chart(self, x, y, title, xlabel, ylabel, filename):
        plt.figure(figsize=(10, 6))
        plt.plot(self.data[x], self.data[y], marker='o', color='orange')
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join('static', 'charts', filename))
        plt.close()

def load_data_from_csv(file_path):
    return pd.read_csv(file_path)