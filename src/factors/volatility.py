"""

1. 极差
2. 成交量加权平均价格:VWAP(Volume Weighted Average Price),是一个非常重要的指标，尤其是对于机构投资者来说。它是指在一定时间内，成交量加权的平均价格。
VWAP可以帮助投资者判断市场的整体趋势和价格水平。代码着金融资产的“平均”价格
3. 中位数
4. 方差
5. 收益率：
简单收益率：R = (P1-P0)/P0
对数收益率：R = ln(P1/P0)，用于计算连续复利收益率，具有可加性，适合时间序列分析。
6. 波动率
越高的波动率意味着价格变化幅度大，风险高；越低的波动率意味着价格变化幅度小，风险低。
波动率是对价格变动幅度的量化描述，通常用标准差来衡量。波动率可以分为历史波动率和隐含波动率两种。
- 年波动率 方差/均值*sqrt(250)
    - 对数波动率的标准差除以其均值，再乘以sqrt(250)得到年化波动率。
- 月波动率 方差/均值*sqrt(250/12)
    - 对数波动率的标准差除以其均值，再乘以sqrt(250/12)得到月化波动率。

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
class TestNumpyStock():
    def __init__(self, file_name):
        self.file_name = file_name
        self.end_price, self.volume = np.loadtxt(fname = self.file_name,
                        delimiter = ",",
                        usecols = (4, 6),
                        unpack = True)

    def test(self):
        self.test_max_and_min()
        self.calc_range()
        self.calc_vwap()
        self.median()
        self.calc_variance()
        self.calc_volatility()

    def test_max_and_min(self):
        print("end_price: ", self.end_price)
        print("volume: ", self.volume)
        print("max_price: {}, min_price: {}".format(np.max(self.end_price), np.min(self.end_price)))
        print("max_volume: {}, min_volume: {}".format(np.max(self.volume), np.min(self.volume)))

    # 计算极差
    # 计算股价近期最高价的最大值和最小值的差值，作为股价波动的一个指标。
    # 计算股价近期最低价的最大值和最小值的差值，作为股价波动的一个指标。
    # 极差（Range）：Range = max(x) - min(x) 一组数据最大值减最小值，是最简单的离散程度指标。
    # 核心作用 1：快速看整体波动幅度
    def calc_range(self):
        print("end_price: ", self.end_price)
        print("volume: ", self.volume)
        print("ptp_price: {}, ptp_volume: {}".format(np.ptp(self.end_price), np.ptp(self.volume)))

    def calc_vwap(self):
        print("avarage_price: {}, average_volume: {}".format(np.mean(self.end_price), np.mean(self.volume)))
        print("avage_price: {}, average_volume: {}".format(np.average(self.end_price, weights=self.volume), np.average(self.volume, weights=self.end_price)))
        print("vwap: {}".format(np.sum(self.end_price * self.volume) / np.sum(self.volume)))

    def median(self):
        print("median_price: {}, median_volume: {}".format(np.median(self.end_price), np.median(self.volume)))

    # 计算方差
    # 方差（Variance）：Var(X) = E[(X - μ)^2]
    # 核心作用 1：衡量数据的离散程度，方差越大，数据的离散程度越大，波动性越大；方差越小，数据的离散程度越小，波动性越小。
    # 核心作用 2：方差是标准差的平方，标准差是方差的平方根，标准差是方差的平方根，标准差是方差的平方根
    def calc_variance(self):
        print("variance_price: {}, variance_volume: {}".format(np.var(self.end_price), np.var(self.volume)))

    def calc_return(self):
        pass

    def calc_log_return(self):
        pass

    # 计算股票收益率、年波动率及月波动率
    # 波动率是对股价变动的一种度量，历史波动率可以根据历史价格数据计算出来。
    # 计算历史波动率的方法有很多种，常用的方法是计算对数收益率的标准差，然后将其年化或月化。
    # 年波动率 = 对数收益率的标准差 * sqrt(250)
    # 月波动率 = 对数收益率的标准差 * sqrt(250/12)
    def calc_volatility(self):
        log_return = np.diff(np.log(self.end_price)) # 这个diff就是计算相邻两个元素的差值，后减去前一个，得到对数收益率
        annual_volatility = np.std(log_return) * np.sqrt(250)
        annual_rate = np.std(log_return) / np.mean(log_return) * np.sqrt(250) # 变异系数年化
        monthly_volatility = np.std(log_return) * np.sqrt(250/12)
        print("log_return: ", log_return)
        print("annual_volatility: {}, monthly_volatility: {}".format(annual_volatility, monthly_volatility))
        print("annual_rate: {}".format(annual_rate))
