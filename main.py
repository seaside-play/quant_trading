from src.data import load_price_from_baostock, load_demo_data_from_baostock
from src.factors import TestNumpyMA
from src.factors import TestNumpyStock
import baostock as bs
import pandas as pd


if __name__ == '__main__':
    print("Hello World in main.py")

    # 获取中国卫星和神州数码的日线行情数据
    # load_price_from_baostock("sh.000300", "2026-01-01", "2026-07-02")
    # load_price_from_baostock("sh.600118", "2026-01-01", "2026-07-02")
    # load_price_from_baostock("sz.000034", "2026-01-01", "2026-07-02")
    # load_demo_data_from_baostock()

    file_name = "./data/raw/demo_data_from_baostock.csv"
    # test = TestNumpyMA(file_name=file_name, N=5)
    # test.test_sma()
    # test.test_exp()
    # test.test_ema()

    test_stock = TestNumpyStock(file_name=file_name)
    test_stock.test()
    