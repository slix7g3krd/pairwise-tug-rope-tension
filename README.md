# pairwise-tug-rope-tension

## 领域

游戏、图形与多媒体

## 主题

拔河的张力子步与权威判定

## 说明

张力按子步约束求解、输入按权威帧号对齐、绳长按连续碰撞。

初始状态下 `game/tugrope.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
