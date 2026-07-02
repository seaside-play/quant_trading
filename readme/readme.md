本仓库记录本人学习量化交易的知识点

中型规范量化工程（推荐生产使用）
quant_trade/
├── README.md              # 项目说明、启动命令、参数说明
├── requirements.txt       # pip依赖清单
├── setup.py               # 打包为本地库，可import内部模块
├── .gitignore             # 忽略csv、图片、缓存、日志
├── config/
│   ├── base.yaml          # 基础全局配置
│   └── strategy.yaml      # 单策略参数窗口、权重、阈值
├── data/
│   ├── raw/               # 原始日线数据
│   ├── cache/             # 缓存计算结果加速
│   └── factors/           # 持久化因子
├── src/
│   ├── __init__.py
│   ├── data/              # 数据层
│   │   ├── loader.py      # 读取价格、np.log、np.diff收益
│   │   └── preprocess.py  # 标准化、去极值、滚动卷积
│   ├── factors/           # 所有因子逻辑
│   │   ├── volatility.py  # 波动率、年化vol计算
│   │   ├── ma.py          # 卷积实现均线
│   │   └── momentum.py
│   ├── backtest/          # 回测核心
│   │   ├── engine.py      # 回测引擎
│   │   └── metrics.py     # 夏普、CV、最大回撤、年化收益
│   ├── utils/             # 通用工具
│   │   ├── math_tool.py   # 卷积、方差、对数收益计算
│   │   └── file_io.py
│   └── strategy/          # 策略逻辑
│       └── single_factor.py
├── scripts/               # 可直接运行的脚本
│   ├── run_backtest.py    # 回测入口
│   └── gen_factor.py      # 批量计算因子
├── logs/                  # 运行日志
└── result/                # 回测输出报表、图片


# 关键目录职责说明（贴合你之前学的知识点）
1. src/data
存放读取收盘价、np.log()、np.diff() 对数收益、数据清洗代码
2. src/factors/volatility.py
日波动率、月波动率、年化 vol = std * sqrt (250) 计算代码
3. src/utils/math_tool.py
封装np.convolve滑动加权、滚动均值、方差、变异系数 CV
4. src/backtest/metrics.py
计算夏普比率、年化收益、最大回撤、变异系数 σ/μ
5. config
统一管理窗口 N、交易日 250、手续费、起止时间，硬编码不写代码里