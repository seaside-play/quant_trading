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


