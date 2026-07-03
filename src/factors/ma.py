'''
date     open     high      low    close   preclose     volume
'''
# import unittest
# import unittest
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# class TestNumpyMA(unittest.TestCase):
class TestNumpyMA():
    def __init__(self, file_name, N=5):
        self.file_name = "./data/raw/demo_data_from_baostock.csv"

    def test_sma(self):
        # 自定义类型：第一列字符串，后两列float
        dtype_spec = [("date", "U10"), ("price", float), ("vol", float)]
        date_str, end_price, volume = np.loadtxt(fname = self.file_name,
                                       dtype=dtype_spec,
                                       delimiter = ",",
                                       usecols = (0, 4, 6),
                                       unpack = True)
        print("end_price: ", end_price)
        N = 5
        weights = np.ones(N) / N
        print("weights: ", weights)
        sma = np.convolve(end_price, weights)[N-1:-N+1]
        print("sma: ", sma)
        x_dates = [datetime.strptime(d, "%Y-%m-%d") for d in date_str]
        print("x_dates: ", len(x_dates))
        print("sma: ", len(sma))
        plt.plot(sma, label='SMA', linewidth=2, color='orange')
        plt.legend()  # 弹出图例，显示两条线分别是什么
        plt.show()

    def test_exp(self):
        end_price, volume = np.loadtxt(fname = self.file_name,
                                       delimiter = ",",
                                       usecols = (4, 6),
                                       unpack = True)
        print("end_price: ", end_price)