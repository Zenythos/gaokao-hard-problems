# 难题多解解析库 · 高考 / 强基

[![在线阅读](https://img.shields.io/badge/在线阅读-打开网页界面-8b5e34)](https://zhuyao-opendeveloper.github.io/gaokao-hard-problems/)

每天 21:00 自动更新一道**有难度、且有多种巧妙做法**的真题，附完整解析、多解法对比、思路建议与变式迁移。

> **建议从网页界面阅读**：GitHub 自带的公式渲染对 `\begin{array}`、`\underbrace`、多行 `$$` 等写法支持不完整，经常显示成乱码。上面那个网页用 KaTeX 渲染，复杂公式、表格、代码块都能正确显示，还带搜索和目录。

## 在线阅读

### https://zhuyao-opendeveloper.github.io/gaokao-hard-problems/

- 左侧按月份分组，支持题目 / 日期 / 学科搜索
- 正文用 KaTeX 渲染，支持 `$...$`、`$$...$$`、`\(...\)`、`\[...\]` 四种定界符
- 每篇底部有上一篇 / 下一篇导航

## 题目范围

| 类别 | 说明 |
| --- | --- |
| 高考 | 全国卷及各自主命题省份真题，压轴题为主 |
| 强基 | 清北等高校强基计划校测题、竞赛预赛难度题 |

学科轮换：**数学 → 物理 → 化学**（三天一循环）。

## 目录结构

```
problems/                        正式解析（网页读取这里）
  YYYY-MM-DD-学科-题目简称.md
  YYYY-MM-DD-学科-强基-题目简称.md
scripts/gen_manifest.py          索引生成脚本
manifest.json                    静态索引（API 不可用时的兜底）
index.html                       网页界面
```

## 索引

| 日期 | 学科 | 题目 | 亮点 |
| --- | --- | --- | --- |
| 2026-12-02 | 物理 | 2024 湖北卷 · 电磁感应双杆模型 | 双杆切割磁感线，动量+能量+电路三线并进 |
| 2026-12-01 | 数学 | [2025 全国一卷第 19 题 · 五倍角压轴](problems/2026-12-01-%E6%95%B0%E5%AD%A6-2025%E5%85%A8%E5%9B%BD%E4%B8%80%E5%8D%B719%E9%A2%98.md) | 8 种解法：和差化积、图像比较、最值定理、五倍角换元、均值不等式配凑、琴生不等式、反证法、抽屉原理 |

## 相关仓库

- [`gaokao-problem-candidates`](https://github.com/zhuyao-opendeveloper/gaokao-problem-candidates)（私有）：待选题库，存放还没解析的原始素材。`selected/` 里的题目会被优先采用。

## 说明

- 内容自动整理自公开真题与教学研究文献，每篇文末列出来源。
- 数理公式使用 KaTeX 语法；GitHub 页面渲染不全时请用上面的网页入口。
- 由千问 Go! 定时任务自动提交，GitHub Actions 自动重建索引。
