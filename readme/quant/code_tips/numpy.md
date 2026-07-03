# np.linspace 详解

1. 基础作用
np.linspace(start, stop, num)
生成一段区间内、数量均匀等分的浮点数序列，区间首尾都会包含，步长自动均分，不用自己算间隔。
和 np.arange 核心区别：
arange(start, stop, step)：给定步长，控制间隔，末尾不一定包含 stop
linspace(start, stop, num)：给定总点数，控制生成多少个数字，首尾必包含