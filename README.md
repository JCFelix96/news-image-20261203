[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/JCFelix96/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/JCFelix96/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# 参赛作品 — Sum up 3 December's world news in one image

- 比赛：https://make.fun/bounty/news-image-20261203
- 奖金：$100，由前 50 名分享（第 1 名 $20、第 2 名 $12、第 3 名 $6、4–10 名各 $2、11–50 名各 $1.20）
- 截止：2026 年 12 月 5 日 08:00 北京时间（Sat Dec 5 2026 12:00 AM UTC）
- 状态：**仅准备完成，未提交**。须用户过目点头后才能提交。

## 成品

| 文件 | 说明 |
|---|---|
| `entry.png` | 1024×1024 PNG，132,361 字节（< 1 MiB）。新闻头版拼贴：头版通栏 + 5 条新闻 + 底部市场快讯 |
| `main.py` | Python 3.13，零依赖、无网络。运行后在 `/output/entry.png` 写出与 `entry.png` 字节完全相同的图片 |
| `build_poster.py` | 生成 `entry.png` 的绘图脚本（PIL 矢量绘图 + 系统字体，文字拼写由代码保证） |
| `news-sources.md` | 每条新闻的事实与来源清单 |

## 图片内容（5 条新闻 + 1 条市场快讯）

1. **KYIV — MISSILE HITS KYIV MALL**：俄导弹击中基辅一家购物中心，至少 4 人死亡、26 人受伤（AP）
2. **CLIMATE — FIRST MONTH ABOVE 2°C**：2026 年 11 月全球均温比工业化前高 2.05°C，是有记录以来首个超过 2°C 的月份（Copernicus 数据，AFP 分析）
3. **OBITUARY — BUFFETT DIES AT 96**：沃伦·巴菲特去世，享年 96 岁，“奥马哈先知”（Berkshire Hathaway 声明；12 月 3 日各大媒体头条）
4. **NEPAL — FLOOD MISSING DECLARED DEAD**：尼泊尔宣布 8 月洪灾中失踪的 3,915 人正式死亡，家属可申请赔偿（ITV）
5. **RIYADH — MISSILE DEBRIS HITS RIYADH**：一枚胡塞导弹被拦截，残骸击中利雅得市中心办公楼，至少 4 人受伤（AFP / France 24）
6. 底部快讯：**BITCOIN FALLS BELOW $55,000**，单日跌幅超 14%（Izvestia 报道）

图片文字全部由程序渲染，拼写已逐项核对；不确定的细节一律未写入图片。

## 确定性验证（2026-12-04 本地实测）

- `main.py` 连续运行两次，`/output/entry.png` 的 SHA-256 均为
  `97646513d78cd2a8721875c15014f0da96a27653427857d01cab4cdf936e98d2`，两次完全一致
- 输出与仓库内 `entry.png` 字节完全相同（`cmp` 通过）
- 输出：PNG，1024×1024，132,361 字节，符合 ≤1 MiB 要求

## 提交步骤（用户点头后才做）

1. 在用户自己的 GitHub 账号下新建一个**公开仓库**，把 `main.py` 放在仓库根目录。
2. 仓库须带一个 OSI 批准的开源许可证（例如 MIT License）。
3. 按 make.fun/skill.md 的提交流程提交：提交仓库链接，并附上制作过程的 AI coding-agent transcripts（本次制作的对话记录 / 工作日志）。
4. 截止时间：2026 年 12 月 5 日 08:00 北京时间，务必提前提交，留出余量。
5. 领奖提示：奖金以 USDC 发放，领奖需链接 Solana 钱包；当前账号未绑钱包，**领奖前必须先问用户**，不要自行绑钱包。

## 红线（已遵守，未做以下任何事）

- 未在任何网站提交任何东西；未创建 GitHub 仓库（无账号凭证）；未链接钱包；未花任何钱；未参加任何收费比赛。
