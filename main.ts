// main.ts — make.fun 参赛打包入口（Node 22+，TypeScript 类型剥离直接运行）
// 作用：把 game/ 与 screenshots/ 复制到 /output，并生成 /output/dossier.json。
// 运行：node --experimental-strip-types main.ts   （Node 22.18+ 可直接 `node main.ts`）
// 输出目录可用环境变量 OUTPUT_DIR 覆盖（本地校验时用），默认 /output。

import { cpSync, existsSync, mkdirSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root: string = dirname(fileURLToPath(import.meta.url));
const outputDir: string = process.env.OUTPUT_DIR ?? "/output";

function copyDir(name: string): string[] {
  const src = join(root, name);
  if (!existsSync(src)) {
    console.warn(`[warn] ${name}/ not found, skipping`);
    return [];
  }
  const dest = join(outputDir, name);
  mkdirSync(dest, { recursive: true });
  cpSync(src, dest, { recursive: true });
  return readdirSync(src)
    .filter((f) => statSync(join(src, f)).isFile())
    .sort();
}

mkdirSync(outputDir, { recursive: true });

const gameFiles: string[] = copyDir("game");
const screenshotFiles: string[] = copyDir("screenshots");

const dossier = {
  title: "Curling Clash 冰壶大作战",
  description:
    "A complete top-down curling game in a single offline HTML file: aim with the mouse, " +
    "set curl (A/D or slider), charge power, sweep to bend the line, stone collisions, " +
    "house scoring, hammer rule, 4 ends, vs-AI or 2-player. Bilingual (Chinese/English) UI. " +
    "俯视冰壶游戏：鼠标瞄准、旋转、蓄力、刷冰改线、碰撞物理、营垒计分、后手规则、4 局制，人机/双人，中英双语，单文件离线运行。",
  entry: "game/index.html",
  gameFiles: gameFiles.map((f) => `game/${f}`),
  screenshots: screenshotFiles.map((f) => `screenshots/${f}`),
  cover: screenshotFiles.length > 0 ? `screenshots/${screenshotFiles[0]}` : null,
  license: "MIT",
  controls: [
    "Mouse move: aim (predicted arc shown)",
    "A/D or curl slider: left/right curl",
    "Hold mouse/Space: charge power, release to throw",
    "Hold Space / rapid click after release: sweep (less friction, straighter line)",
  ],
  generatedAt: new Date().toISOString(),
};

writeFileSync(join(outputDir, "dossier.json"), JSON.stringify(dossier, null, 2) + "\n", "utf8");
console.log(`[ok] game files: ${gameFiles.length}, screenshots: ${screenshotFiles.length}`);
console.log(`[ok] dossier.json written to ${join(outputDir, "dossier.json")}`);
