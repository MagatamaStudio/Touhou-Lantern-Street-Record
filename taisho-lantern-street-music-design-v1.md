# 东方灯街录 ～ 记得一切的街 —— 音乐与音效设计稿 v1（实现向）

> 对应主设计稿 `taisho-lantern-street-design-v3.md` 第 10 章（方向与曲目表）。本稿把第 10 章落到 **Danmakufu ph3 [.1 pre6a open]** 的音频接口与现有脚本结构上：曲目如何命名与触发、循环怎么切、音效在哪些脚本里播、限流怎么做、分几步做完、每步怎么验收。

---

## 0. 目标与范围

- 范围：18 首 BGM + 4 条短乐句 + SE 清单 + 脚本接入 + 占位音频方案 + 制作/入库/验收流程。
- 不在本稿：曲目艺术定稿之外的编曲细节（旋律写作在 MuseScore 工程中迭代）、正式美术、配音。
- 所有曲目**原创**，不引用东方 Project 或其它既有作品旋律。
- 先做「可运行、可替换」：程序生成的占位音频先把触发/循环/限流全部跑通，正式曲逐首替换，文件名与播放参数不变。

---

## 1. 引擎音频能力与约束

已确认的脚本接口（`func_common_dx.html`）：

| 函数 | 说明 |
|---|---|
| `LoadSound(引数1: 路径)` | 预载音频文件 |
| `RemoveSound(引数1: 路径)` | 释放音频 |
| `PlayBGM(路径, 循环开始秒, 循环结束秒)` | 作为 BGM 循环播放；起止秒可带小数（如 2.5） |
| `PlaySE(路径)` | 播放效果音 |
| `StopSound(路径)` | 停止指定音频 |

- 支持格式：`wav` / `ogg` / `mp3`。**BGM 用 OGG Vorbis 44.1 kHz 立体声**（母带留 WAV）；**SE 与短乐句用 WAV 44.1 kHz 16-bit**（短且要即时响应）。
- **脚本没有音量/淡入淡出接口**（找不到 SetVolume/SetBgm 之类绑定；键位/画面由 `config.exe` 管）。应对：
  - 0 dB 电平靠**导出时定死**（见 §4 的混音标准），BGM/SE 相对音量在导出时定好；
  - 循环曲自带前奏/收尾；淡出用曲内淡出或 `StopSound` 硬切（Stage Clear 处直接切到短乐句）；
  - 暂停降音量、Options 音量条：脚本层暂不做，列在待确认项（引擎无接口）。
- `PlayBGM` 的循环：**前奏只播一次**的写法是 `PlayBGM(path, introSec, endSec)`（introSec=前奏结束时刻，endSec=循环尾时刻）。每首循环曲必须给出 `introSec / loopEndSec` 两个数。
- 音频路径：按引擎的路径规则（`GetModuleDirectory()` 相对）；本项目统一放 `script/TSLSR/sound/`，脚本里用 `GetCurrentScriptDirectory() ~ "../sound/..."`。
- 部署：`deploy_dev.ps1` 只把 `.dnh` 与代码型 `.txt` 转 UTF-16LE，其余（含 ogg/wav）原样复制；无需改动。
- SE 通道/并发未知：脚本侧做**限流**（见 §5），不要每颗敌弹都播。

---

## 2. 音乐方向与动机（承接主稿 10.1）

- 大正浪漫、旧街、怀旧但不悲伤：手风琴、钢琴、弦乐、单簧管、铜管、风琴、八音盒、铃、打击乐为主；避免现代电子舞曲/重合成器音色。
- **灯街主题**：4 小节动机（记作 M0）。出现位置：标题 01（主呈示）、6 面 Boss 14（再现）、结局 17（钢琴/弦乐慢板）、Staff 18（全员合奏）。各面道中/Boss 另有各自的短动机 M1~M8。
- 结构：**前奏 + 循环主体**（`introSec` = 前奏长度；无前奏则 `introSec=0`）。禁止长段静音/淡出；循环曲不得以淡出结尾。

---

## 3. 曲目表（实现版）

文件名：`script/TSLSR/sound/bgm/bgmNN.ogg`（编号同主稿 10.2，不显示给玩家）。

| 编号 | 用途 | 曲名（主稿 10.2） | BPM | 循环结构（前奏 I / 循环尾 E，例） | 触发位置（脚本） |
|---|---|---|---|---|---|---|
| 01 | 标题 | 灯影夜行 ～ Lanterns of the Bygone Street | 84 | 1:30 循环（约 I≈0:08，E=1:30.0） | `TSLSR_Package_Main.dnh`：标题菜单开始时 |
| 02 | 自机选择 | 灯下の三人 | 104 | 0:55 循环（I≈0:04，E=0:55.0） | 选人画面开始；难度选择沿用 |
| 03 | 1 面道中 | 宵街の灯 | 132 | 1:40 循环 | 1 面 TStage 启动（道中 BGM 贯穿道中 A→中 Boss→道中 B） |
| 04 | 1 面 Boss | 小灯のひとりごと | 148 | 1:20 循环 | 1 面 Boss 入场对话结束后 |
| 05 | 2 面道中 | 支線の時刻表 | 126 | 1:40 循环 | 2 面 |
| 06 | 2 面 Boss | 終電は来ない | 156 | 1:20 循环 | 2 面 |
| 07 | 3 面道中 | 硝子越しの夢 | 116 | 1:40 循环 | 3 面 |
| 08 | 3 面 Boss | 陳列された昨日 | 146 | 1:20 循环 | 3 面 |
| 09 | 4 面道中 | 活字の海 | 136 | 1:40 循环 | 4 面 |
| 10 | 4 面 Boss | 号外・永夜 | 160 | 1:20 循环 | 4 面 |
| 11 | 5 面道中 | 忘れられた社 | 108 | 1:45 循环 | 5 面 |
| 12 | 5 面 Boss | 消えない灯 | 142 | 1:20 循环 | 5 面 |
| 13 | 6 面道中 | 百灯の街 | 140 | 1:45 循环 | 6 面 |
| 14 | 6 面 Boss | 長明 ～ The Street That Never Sleeps | 168 | 1:40 循环（主题再现） | 6 面 |
| 15 | Extra 道中 | 白昼の踏切 | 118 | 1:30 循环 | Extra 关 TStage 启动 |
| 16 | Extra Boss | 昼灯 ～ Lamp Unlit | 154 | 1:20 循环 | Extra Boss 入场对话结束后 |
| 17 | 结局 | 街の終わりに | 82 | 2:00（可淡出，不循环） | 8.4 结局文本画面 |
| 18 | Staff | 灯を消す日 | 102 | 2:00 循环（主题） | Staff / 解锁演出时 |

短乐句放 `script/TSLSR/sound/jingle/`：

| 文件 | 用途 | 长度 | 触发 |
|---|---|---|---|
| `j_clear.wav` | Stage Clear | 5~8s | `ShowStageClear` 打开时（先 `StopSound` 掉 Boss 曲） |
| `j_gameover.wav` | Game Over | 5~8s | `ShowGameOver` 打开时（先停 BGM） |
| `j_unlock.wav` | Extra Unlock | 3~5s | Extra 解锁提示（可叠加 `se_unlock` 二选一） |
| `j_allclear.wav`（可选） | All Clear | 8~12s | 三自机结局后接 Staff 曲 |

**状态切换规则（实现要点）**

1. 标题/选人：进入标题播 01；选人播 02；回标题切回 01；进入关卡前 `StopSound(01/02)`。
2. 道中 BGM 从 `TStage` 开始贯穿到 Boss 入场（中 Boss 用道中 BGM，不换曲）。
3. Boss 入场：**战前对话期间不换曲**；对话结束、创建 Boss 场景前切 Boss BGM（`StopSound(道中)` → `PlayBGM(bgmBoss, I, E)`）。
4. 阶段切换（非符→符卡→非符→终符）**不换曲**；超时/击破清弹也不换。
5. Boss 战结束：`StopSound(bgmBoss)` → 败北对话（静音或短乐句）→ 回到 `ShowStageClear` 播 `j_clear` → 自动进下一面时保持静音直到下一面 `TStage` 启动播新道中曲。
6. Game Over：先 `StopSound` 当前曲 → `PlaySE(j_gameover)`；Continue 重开本关 → 重新播该关道中曲；回标题 → 播 01。
7. 暂停：脚本无法降音量；暂停时**不停止 BGM**（保持当前曲不断），只有 Return to Title 时停止并切回 01。
8. Extra 解锁后回到标题：播 01（不必打断）。

---

## 4. 音频素材规格与混音标准

- BGM：OGG Vorbis 44.1 kHz 立体声（q5~q7），峰值 ≤ **-1 dBFS**，整体约 **-14~-16 LUFS**；首尾无静音；循环接点（E 处）留 1~2 个采样衔接，无爆音；前奏长度 `introSec` 写入曲目表。
- SE / 短乐句：WAV 44.1 kHz 16-bit；单声道可；时长尽量短（射击/拾取类 ≤0.15s，宣言/爆炸类 ≤0.8s）；避免极高频刺耳。
- 相对电平（导出时定死）：BGM 作为基准（约 -16 LUFS）；SE 峰值比 BGM 高 2~4 dB 但不刺耳；射击音当 BGM 播放时要仍可辨但不盖过符卡宣言/警告音。
- 母带与工程：`audio_src/sound/` 放 `.mscz`/WAV 母带；`CREDITS.md` 记录每首的作曲/乐器/音源许可；游戏内只放 ogg/wav。

---

## 5. SE 清单与脚本接入点

SE 放 `script/TSLSR/sound/se/`，命名 `se_*.wav`。**触发点全部在现有脚本内有明确位置**：

| 文件 | 用途 | 触发位置 | 限流/备注 |
|---|---|---|---|
| `se_shot_reimu.wav` / `se_shot_marisa.wav` / `se_shot_aya.wav` | 自机射击 | `TSLSR_PlayerCommon.txt` 的 `TShot`（发弹处） | 每 6f 才发一次弹，直接随发弹播即可 |
| `se_hit.wav` | 命中敌机/Boss | 命中判定归引擎，脚本侧可用 `GetScore()`/敌机生命变化对照最简做法：暂由 Boss/敌机被击破统一播 `se_break_*`，命中音可在 Boss 场景 `@MainLoop` 监听生命下降（每 4f 限流） | 简化：先只做击破音 |
| `se_graze.wav` | 擦弹 | `TSLSR_PlayerCommon.txt` `@MainLoop`：记录上一次 `GetGraze()`，增加时播；间隔 ≥4f | 低频、轻 |
| `se_hitplayer.wav` | 中弹/死亡炸弹 | `TSLSR_PlayerCommon.txt` `@Event case(EV_PLAYER_SHOOTDOWN)` 与 `EV_PLAYER_REBIRTH` | 强烈但不刺耳 |
| `se_bomb_reimu.wav` / `se_bomb_marisa.wav` / `se_bomb_aya.wav` | Bomb 发动 | `TSLSR_PlayerCommon.txt` `TSpell` 开头（按 `gCharId` 选） | 与各自 Bomb 主题一致 |
| `se_enemy_shot.wav` | 敌机射击（轻） | 道中敌机 `fireTimer<=0` 分支，**每只敌机首次/每 30f 限一次**，不全播 | P1 |
| `se_break_s.wav` / `se_break_m.wav` | 敌机击破（小/中） | 道中敌机任务生命归零处 | |
| `se_midboss_out.wav` | 中 Boss 退场 | 中 Boss 场景结束（`TStage` 中 Boss wait 之后） | |
| `se_spell_declare.wav` | 符卡宣言 | 各 Boss 公共脚本 `TPhaseSpell1/SpellA/SpellB/Final` 的 `StartSpell` 处 | 与字样动画同步 |
| `se_spell_get.wav` | 符卡夺取成功 | 各 Boss `@Event case(EV_GAIN_SPELL)` | |
| `se_spell_fail.wav` | 夺取失败（超时/中弹/Bomb） | `TStageDropsAndScore` 的 else 分支（未夺取且非超时）或 `EV_TIMEOUT` | |
| `se_spell_warn.wav` | 最后 10 秒警告 | Boss 脚本：`GetEnemyBossSceneInfo` 计时或自有倒计时，剩 10s 播一次 | 每符卡一次 |
| `se_boss_break.wav` | Boss 阶段切换/击破 | 各 Boss `TEnd`（击破/超时都算结束）（可区分） | 与阶段结束提示一致 |
| `se_item_power.wav` / `se_item_point.wav` / `se_item_frag.wav` | 道具拾取 | `TSLSR_PlayerCommon.txt` `@Event case(EV_GET_ITEM)`（按 `itemType`） | 碎片音留给碎片系统 |
| `se_item_auto.wav` | 自动回收 | 同上（可选合并） | |
| `se_menu_move.wav` / `se_menu_ok.wav` / `se_menu_cancel.wav` | 菜单光标/确认/取消 | `TSLSR_Package_Main.dnh`：`ShowTitleMenu/SelectCharacter/SelectDifficulty/RunPauseScene/ShowGameOver/ShowStageClear` 的按键分支 | 细小柔和 |
| `se_pause.wav` | 暂停 | `RunPauseScene` 开头 | |
| `se_dialogue.wav` | 对话框文字推进 | `StageCommon.txt` / Stage1~3 / StageExtraMain 的 `ShowDialogueLine` 确认分支 | 极短、可后续加关闭项 |
| `se_stage_start.wav` | 关卡开始 | `TStage` 开头标题卡处 | 与短乐句协调 |
| `se_unlock.wav` | Extra 解锁 | 第 6 面 Clear 且触发解锁处 | 与 `j_unlock` 二选一或组合 |
| 环境音（P1） | 电车铃、玻璃碎、钟声、印刷机、墨滴、神社铃、灯罩风、白昼鸟鸣 | 各面 `TStage` 定时触发（如每 6~12s 一次） | 每关 1~3 个，轻音量 |

**实现约定**

- 所有 SE 只用 `PlaySE(path)`；同一文件同帧重复触发要避免（脚本侧限流，见上表）。
- 音频播放集中写成少量辅助函数，避免散落：建议新增 `game/TSLSR/sound/SoundCommon.txt`（`#include` 到需要的脚本里），提供：
  - `PlayBgmFile(let dir, let num)`（内部按曲目表查 intro/end 秒，或由调用方传 intro/end）
  - `PlaySeFile(let dir, let name)`
  - `StopBgmFile(let dir, let num)`
- 注意脚本命名规则：Danmakufu 变量/函数名不能用引擎保留名；已踩过 `result`、`int`；新函数名用 `Tslsr_` 前缀最稳。
- 部署：音频文件原样复制；新增 `sound/` 目录随 `game/TSLSR/` 自动进引擎 `script/TSLSR/sound/`。

---

## 6. 占位音频方案（先通接线，再替换正式曲）

与美术占位图同一思路，新增 `game/tools/gen_music_placeholders.py`：

- 用纯 Python（wave/struct/math）合成：
  - BGM 占位：按曲目表 BPM 用方波/正弦/三角拼 8~16 小节“前奏 + 循环主体”，导出 WAV 再转 OGG（无 OGG 编码器时先出 WAV，只用于接线；正式曲再换 OGG）；
  - SE 占位：短正弦/噪声包络的 beep（射击 30ms、宣言 200ms、击破 150ms 等）。
- 占位期 `PlayBGM` 的 intro/end 秒按曲目表给一致的值，替换正式曲时只需换文件（保持采样率 44.1 kHz 与文件名一致）。
- 生成器不入游戏运行；正式曲到位后删除占位文件或保留为开发模式。

---

## 7. 脚本改动一览（落地清单）

| 文件 | 改动 |
|---|---|
| `game/TSLSR/sound/SoundCommon.txt`（新） | BGM/SE 辅助函数 + 曲目表 `BTrackNum → 文件 / intro / end` 查询（用 if 链，不用数组表也行） |
| `game/TSLSR/TSLSR_Package_Main.dnh` | 标题 01 / 选人 02 / 回标题切 01；Game Over、Stage Clear 短乐句与停 BGM；菜单 SE；Extra 解锁短乐句/SE |
| `stages/StageCommon.txt`、`Stage1Main.txt`~`Stage3Main.txt`、`StageExtraMain.txt` | 进关播道中曲；Boss 对话后切 Boss 曲；Boss 结束停曲；关卡字幕/对话 SE |
| `bosses/AkatouCommon.txt`、`SuzunoCommon.txt`、`RuriCommon.txt`、`RudkoCommon.txt`、`TomoriCommon.txt`、`NagaakiCommon.txt`、`HirukariCommon.txt`、`BossScaffold.txt` | 符卡宣言/夺取成功/失败/最后 10s 警告/阶段结束 SE；对话后的 Boss 曲切换也可放这里（由 `@Event` 或 `TEnd` 通知） |
| `players/TSLSR_PlayerCommon.txt` | 射击 SE、Bomb SE、中弹 SE、道具 SE、擦弹 SE（`GetGraze` 变化监听） |
| `game/tools/deploy_dev.ps1` | 无需改动（非代码文件原样复制）；确认 `sound/` 在部署树内 |

> Boss BGM 切换位置建议放在 Stage 侧（`PlayBossDialogueBefore()` 之后、`CreateBossScene(...)` 之前），因为 Stage 脚本此时已知是 Boss 战；Boss 公共脚本只管符卡 SE 与阶段结束 SE。

---

## 8. 制作流程与验收

1. 每首曲子先写清：调性、BPM、前奏小节数、循环总小节数、`introSec/loopEndSec`、动机编号（M0~M8）、乐器、响度目标。
2. MuseScore Studio 4 编曲，导出 WAV 44.1 kHz 立体声母带 → 检查首尾静音/爆音/响度 → 导出 OGG。
3. 自检（无窗口可写脚本检查）：峰值 ≤ -1 dBFS、首尾无静音、循环点（E 处）连续；`introSec` 与 `loopEndSec` 与曲目表一致。
4. 写进脚本 → 用 `validate_dnh.py` 确认无未知函数/括号错误 → 实机听。
5. 入库：`game/TSLSR/sound/bgm|se|jingle`，母带与 `.mscz` 放 `audio_src/`，`CREDITS.md` 记来源许可。

**验收标准**

- 标题→选人→关卡→Boss→Stage Clear→下一面，BGM 切换无错音、无残留旧曲、循环无缝、前奏只播一次。
- 符卡宣言/夺取成功/失败/最后 10 秒警告四类 SE 在正确时机且互不掩盖。
- 同一帧重复 SE 不出爆音；射击 SE 不盖过符卡宣言。
- Extra 解锁 → 标题 → Extra 关流程内的曲目与短乐句正确。

---
