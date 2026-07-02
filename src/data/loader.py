import baostock as bs
import pandas as pd

def load_price():
    pass

def load_demo_data_from_baostock():
    # 登录（无需账号密码）
    lg = bs.login()
    # 获取神州数码日线
    rs = bs.query_history_k_data_plus(
        code="sh.600118",
        fields="date,open,high,low,close,preclose,volume",
        start_date="2026-06-1",
        end_date="2026-07-02",
        frequency="d")
    data = []
    while (rs.error_code == '0') & rs.next():
        data.append(rs.get_row_data())
    result = pd.DataFrame(data, columns=rs.fields)
    # print(result.head())
    result.to_csv("./data/raw/demo_data_from_baostock.csv", index=False)

    bs.logout()

def load_price_from_baostock(stock_code, start_date, end_date):
    #### 登陆系统 ####
    lg = bs.login()
    # 显示登陆返回信息
    print('login respond error_code:'+lg.error_code)
    print('login respond  error_msg:'+lg.error_msg)
    
    #### 获取沪深A股历史K线数据 ####
    # 参考地址：https://www.baostock.com/mainContent?file=stockKData.md
    # 详细指标参数，参见“历史行情指标参数”章节；“分钟线”参数与“日线”参数不同。“分钟线”不包含指数。
    # 分钟线指标：date,time,code,open,high,low,close,volume,amount,adjustflag
    # 周月线指标：date,code,open,high,low,close,volume,amount,adjustflag,turn,pctChg
    rs = bs.query_history_k_data_plus(stock_code, # "sh.600118",
        "date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST",
        start_date=start_date, # '2026-01-01', 
        end_date=end_date, # '2026-07-02',
        frequency="d", adjustflag="3")
    print('query_history_k_data_plus respond error_code:'+rs.error_code)
    print('query_history_k_data_plus respond  error_msg:'+rs.error_msg)
    
    #### 打印结果集 ####
    data_list = []
    while (rs.error_code == '0') & rs.next():
        # 获取一条记录，将记录合并在一起
        data_list.append(rs.get_row_data())
    result = pd.DataFrame(data_list, columns=rs.fields)
    
    #### 结果集输出到csv文件 ####   
    csv_name = "./data/raw/history_A_stock_" + stock_code + "_k_data.csv"
    result.to_csv(csv_name, index=False)
    print(result)


