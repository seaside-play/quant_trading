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
        # self.file_name = "./data/raw/demo_data_from_baostock.csv"
        self.file_name = file_name
        self.N = N

    def test_sma(self):
        # 自定义类型：第一列字符串，后两列float
        dtype_spec = [("date", "U10"), ("price", float), ("vol", float)]
        date_str, end_price, volume = np.loadtxt(fname = self.file_name,
                                       dtype=dtype_spec,
                                       delimiter = ",",
                                       usecols = (0, 4, 6),
                                       unpack = True)
        print("end_price: ", end_price)
        weights = np.ones(self.N) / self.N
        print("weights: ", weights)
        sma = np.convolve(end_price, weights)[self.N-1:-self.N+1]
        print("sma: ", sma)
        x_dates = [datetime.strptime(d, "%Y-%m-%d") for d in date_str]
        print("x_dates: ", len(x_dates))
        print("sma: ", len(sma))
        plt.plot(sma, label='SMA', linewidth=2, color='orange')
        plt.legend()  # 弹出图例，显示两条线分别是什么
        plt.show()

    # 指数衰减
    def test_exp(self):
        # end_price, volume = np.loadtxt(fname = self.file_name,
        #                                delimiter = ",",
        #                                usecols = (4, 6),
        #                                unpack = True)
        x = np.arange(5)
        y = np.arange(10)
        print("x: {}".format(np.exp(x)))
        print("y: {}".format(np.exp(y)))
        # 进行指数衰减计算，这里是线性衰减
        print("linespace: {}".format(np.linspace(-1, 0, 5)))
        # print("end_price: ", end_price)

    def test_ema(self):
        end_price, volume = np.loadtxt(fname = self.file_name,
                                       delimiter = ",",
                                       usecols = (4, 6),
                                       unpack = True)
        x = np.arange(5)
        y = np.arange(10)
        print("x: {}".format(np.exp(x)))
        print("y: {}".format(np.exp(y)))
        n = self.N
        weights = np.exp(np.linspace(-1, 0, n))
        weights /= weights.sum()  # 归一化
        print("weights: {}".format(weights))
        # 进行历史数据进行指数衰减计算
        ema = np.convolve(end_price, weights)[n-1:-n+1]
        print("ema: ", ema)

        t = np.arange(n-1, len(end_price))
        plt.plot(t, end_price[n-1:], linewidth=1, label='Price')
        plt.plot(t, ema, linewidth=2, label='EMA')
        plt.legend()  # 弹出图例，显示两条线分别是什么
        plt.show()