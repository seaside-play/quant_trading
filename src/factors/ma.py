'''
date     open     high      low    close   preclose     volume
'''
# import unittest
# import unittest
import numpy as np
import matplotlib.pyplot as plt

# class TestNumpyMA(unittest.TestCase):
class TestNumpyMA():
    def __init__(self):
        self.file_name = "./data/raw/demo_data_from_baostock.csv"

    def test_sma(self):
        end_price, volume = np.loadtxt(fname = self.file_name,
                                       delimiter = ",",
                                       usecols = (4, 6),
                                       unpack = True)
        print("end_price: ", end_price)
        N = len(end_price)
        weights = np.ones(N) / N
        print("weights: ", weights)
        sma = np.convolve(end_price, weights, mode='valid')[N-1:-N+1]
        print("sma: ", sma)

    def test_exp(self):
        end_price, volume = np.loadtxt(fname = self.file_name,
                                       delimiter = ",",
                                       usecols = (4, 6),
                                       unpack = True)
        print("end_price: ", end_price)