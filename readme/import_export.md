__init__.py 完整作用（结合你的量化工程讲解）
1. 核心基础作用：把文件夹变成 Python 包（package）
Python 规定：只有包含 __init__.py 的文件夹，才能被 import 导入。
以你的项目 src/ 举例：


        src/
        ├── __init__.py
        ├── data/
        │   └── __init__.py
        ├── factors/
        │   └── __init__.py

有了 src/__init__.py，你才能全局写：

        from src.data.loader import load_raw_price
        from src.factors.volatility import calc_annual_vol

如果删掉所有 __init__.py，执行上面代码会直接报错 ModuleNotFoundError。

空文件也生效，哪怕里面一行代码不写。

2. 简化导入：统一对外暴露接口（工程化最常用）

你可以在 __init__.py 提前导出函数 / 类，上层调用更简洁。
示例：src/factors/__init__.py

        # 提前导出
        from .volatility import calc_annual_vol, calc_daily_vol
        from .ma import rolling_ma_conv

        # 外部只需一层导入
        from src.factors import calc_annual_vol, rolling_ma_conv
        # 不用写 from src.factors.volatility import calc_annual_vol

3. 包初始化：导入包时自动执行内部代码

当你执行 import src.factors，会自动运行该目录下 __init__.py 的所有代码。
可以在这里：
全局初始化常量（一年交易日 250、手续费默认值）
打印包版本、日志初始化
全局异常捕获、工具预加载
示例 src/__init__.py

        # 全局常量，整个项目通用
        TRADING_DAYS = 250
        RISK_FREE_RATE = 0.02

        print("量化包 src 已加载")


任意文件直接使用：

        from src import TRADING_DAYS


4. 控制 import * 的导出范围：__all__

在 __init__.py 定义 __all__，限制 from xxx import * 能拿到哪些内容，隐藏内部私有工具。

src/utils/__init__.py

        from .math_tool import conv_rolling, calc_cv
        from .file_io import load_csv

        # 仅开放这两个函数给外部
        __all__ = ["conv_rolling", "calc_cv"]

5. 区分普通文件夹 vs Python 代码包
没有 __init__.py 的文件夹只是普通文件目录，Python 不会识别为模块，无法跨目录导入，这也是中型工程每层目录都新建空 __init__.py 的原因。

结合你的量化项目实操规范


- 所有层级目录（src/、src/data/、src/factors/、src/utils/）都新建空 __init__.py，保证全局导入不报错；
- 核心模块的 __init__.py 统一导出因子、回测类，简化上层脚本代码；
- 顶层 src/__init__.py 存放全局固定参数（年化交易日、无风险利率等），全项目复用。


补充小知识点
Python3.3+ 支持命名空间包，无 __init__.py 也能导入，但工程、打包、pip install -e . 时极易出兼容问题，规范项目必须手动添加；
空 __init__.py 是行业标准写法，仅用于标记包，不需要额外代码。