# AGENTS.md

Advent of Code 2016 的解题仓库：一天一个目录，纯 Python 标准库，不做工程化。

## 目录结构

```
dayN/
├── a.py          第 1 问（part 1）
├── b.py          第 2 问（part 2）
├── example.txt   题面里的样例输入
├── input.txt     从 adventofcode.com 拿到的实际输入
└── ...           确实需要时才出现的辅助文件（如线性求解器、可视化产物）
```

- 目录名不加前导零：`day1`、`day2` …… `day10`。
- 第 2 问从 `a.py` 复制出 `b.py` 再改，不要在一个脚本里塞两套逻辑。
- 样例文件与脚本按需对应：两问共用一份样例时只放 `example.txt`；题面给了多组样例时用 `example1.txt`、`example2.txt`，按题面顺序编号。
- `example.txt` 只放题面给出的输入数据本身，不放题面文字、期望输出或注释；期望值在脚本里直接断言或对照。
- `input.txt` 一律提交，便于复算历史答案。
- 辅助脚本和产物（如 `b.svg`）与解题脚本同目录，不另建公共模块，除非同一天多个脚本确实共用。

## 脚本规范

- 纯脚本，没有 `main()`、没有 `argparse`、不引入第三方依赖。
- 输入路径只从命令行取，第一行就打开文件：

  ```python
  import sys

  with open(sys.argv[1]) as f:
      ...
  ```

- 直接在顶层求解，`print` 出结果，一个答案一行；不要输出额外调试信息，需要时再临时加、提交前删掉。
- 重复计算用标准库（`functools.lru_cache`、`itertools`、`collections`），不要手写缓存或自己造轮子。
- 逻辑复杂到需要拆分时，提取函数或小类，必要时单独成文件。
- 变量命名可以短，但要能看出含义；不要写解释「这段代码在干什么」的注释。

## 运行与验证

```bash
python3 dayN/a.py dayN/example.txt    # 先对样例
python3 dayN/b.py dayN/example.txt
python3 dayN/a.py dayN/input.txt      # 再跑实际输入
```

- 样例结果必须与题面文字一致，否则不要提交。
- 最终答案以 `input.txt` 的运行结果为准；题面额外给出的几个示例也顺手验一遍。

## 环境

- 系统 `python3`（`/opt/homebrew/bin/python3`，3.15）足够，只用标准库。
- 万一某个思路需要额外依赖，用 conda 环境跑，不要往仓库里装包或添加依赖清单。

## Git

- 一天一个提交，提交信息沿用 `solve dayN`（如 `solve day1`）；第二问补完再单独提交时用 `solve dayN part 2`。
- 提交前确认没有带入 `__pycache__/`、临时文件、调试产物。
- 仓库没有 `CHANGELOG.md` 和 `META` 文件，不需要维护版本号。
