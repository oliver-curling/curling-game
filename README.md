# Curling Clash · 冰壶大作战

[![make.fun](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![rank](https://make.fun/badge/best-curling-game-20261228-2125/oliver-curling/curling-game/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![reward](https://make.fun/badge/best-curling-game-20261228-2125/oliver-curling/curling-game/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)

make.fun 比赛「Make the best curling game」参赛作品。
原创、完整的俯视冰壶游戏，单文件静态页面，离线运行、零网络请求，桌面浏览器键盘+鼠标操作，中英双语界面。

## 玩法

- 红蓝两队轮流投壶，每局每队 4 壶，共 4 局；平局自动加赛一局。
- 默认人机对战（玩家执红，蓝队 AI 会占位 / 击打 / 刷冰），可一键切换双人对战。
- 营垒（house）计分：离圆心最近的壶所在队得分，得分壶数为比分；后手（hammer）规则完整——得分方交出后手，空局保留后手。
- 物理：旋转弧线（越慢弯越明显）、等质量弹性碰撞（可击打撞飞占位壶）、滑行轨迹、出界与前掷线（hog line）违规移除。

## 操作

| 操作 | 动作 |
|---|---|
| 鼠标移动 | 瞄准（显示预测弧线虚线 + 落点标记） |
| A / D 或旋转滑杆 | 左右旋（curl） |
| 按住鼠标 / 空格蓄力，松开 | 投壶（力度条往返蓄力，太轻取消） |
| 投出后按住空格 / 快速点击 | 刷冰：摩擦降低、滑得更远、弧线变直，鼠标上下微调线路（有刷冰体力条） |

约 52% 力度正好滑到营垒中心，满力可击打穿透。

## 仓库结构

```
.
├── main.ts            # 打包入口（Node 22）：拷 game/ 与 screenshots/ 到 /output，buildDossier 生成 dossier.json
├── STRATEGY.md        # 策略/设计/操作说明（英文）
├── README.md
├── serve.ts           # 本地静态服务器（node serve.ts → http://localhost:8080）
├── shots.json         # 截图场景清单（?shot=play|start|end）
├── .makefun/owner.json# 钱包 claim 文件
├── game/
│   └── index.html     # 游戏本体（单文件，内联 CSS/JS，零外部资源）
├── screenshots/       # 真实游戏截图（第一张为封面）
└── vendor/
    └── makefun-game.ts# kit 库文件（原样保留，勿改）
```

本地运行游戏：直接用桌面 Chrome 打开 `game/index.html`。
本地校验打包：`mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`（Node 22.18+）。

## 提交清单（make.fun）

- [x] `game/index.html` 桌面 Chrome 直接可玩，全部资源在 game/ 内，≤993 文件 / ≤48MiB，index.html ≤1MiB
- [x] 根目录 `main.ts`：拷 `game/`、`screenshots/` 到 `/output` 并生成 `dossier.json`
- [x] `vendor/makefun-game.ts`：kit 原样放入（sha256 与 kit 一致）
- [x] `STRATEGY.md` + `.makefun/owner.json`（钱包 claim）
- [ ] `screenshots/` 3–4 张真实截图：PNG/JPEG，每张 ≤256KiB，长边 ≤1280、短边 ≥480，第一张为封面，不得修图/拼接
- [ ] 公开 GitHub 仓库（开赛后创建）或源码包
- [ ] **AI 会话记录（必填）**：构建本作品的 agent 会话记录，会话须在开赛后开始——由主流程附上
- [ ] Solana 钱包登录参赛 / 收款（USDC）
- 截止：2027-01-05 05:25（页面本地时间）；每天最多提交 10 次、总共 20 次，以最后一次（或自选 final）为准。

比赛页：https://make.fun/bounty/best-curling-game-20261228-2125
