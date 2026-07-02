Q:如何防止循环导入

分步讲清楚 from A import B 完整含义
1. 先拆分语法
python
运行
        from 模块/包 import 名字

from：关键字，指定来源位置（文件夹包 /.py 文件）
import：关键字，作用是把目标名字加载到当前脚本作用域，直接使用

两种场景对应你的量化项目

# 场景 1：来源是单个 .py 文件（模块 module）
文件：src/factors/volatility.py
内部写了函数：calc_annual_vol()
写法：
python
运行
        # from 【文件路径对应的模块】 import 【文件里的函数/变量/类】
        from src.factors.volatility import calc_annual_vol

这里：

        src.factors.volatility = 对应 volatility.py 整个文件，叫模块
        calc_annual_vol = 这个 py 文件里定义的函数，就是你说的 “py 源文件中的函数”

# 场景 2：来源是文件夹包（package，带 init.py）
文件夹 src/factors/ 是包，在 src/factors/__init__.py 提前导出了函数：
python
运行
        # src/factors/__init__.py
        from .volatility import calc_annual_vol
就可以简写：
python
运行
        # from 【包】 import 【__init__.py 导出的名字】
        from src.factors import calc_annual_vol

此时 import 后面的东西不是直接来自 py 文件，而是来自包的初始化文件暴露的内容。

2. import 后面可以是什么？不只有函数
一个 .py 文件里能导出的所有东西都能 import：
函数：def calc_vol():
类：class BackTestEngine:
常量变量：TRADING_DAYS = 250
子模块（另一个 py 文件）
python
运行
        # 导入整个py文件模块
        from src.factors import volatility
        # 再调用里面函数
        volatility.calc_annual_vol()
3. 和单纯 import 做对比，更容易理解
python
运行
        # 1. 只导入模块（整个py文件）
        import src.factors.volatility
        # 使用时必须写完整路径
        src.factors.volatility.calc_annual_vol()

        # 2. from ... import 直接把函数拿出来，简化调用
        from src.factors.volatility import calc_annual_vol
        calc_annual_vol() # 直接用

from X import Y 的本质：从 X 里提取 Y，放到当前脚本，省去写长路径。

4. 一句话总结你的疑问

from xxx import yyy 里 import 是加载引入的关键字；
绝大多数日常场景下，import 后面的 yyy 就是对应 .py 源文件里写的函数、类、变量；
如果前面是文件夹包，则是读取该目录 __init__.py 里提前导出的名称。