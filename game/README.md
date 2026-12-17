# 东方灯街录 —— 游戏源码目录

本目录是真正的游戏源码。`TSLSR/` 是 Danmakufu 包（会被复制到引擎的 `script/TSLSR/`）。

## 目录结构

```text
game/
  TSLSR/                         # Danmakufu 包
    TSLSR_Package_Main.dnh       # 包入口：标题 → 选自机 → 难度 → 第 1 面 → 结束画面
    title_bg.png                 # 标题画面占位背景
    players/
      TSLSR_PlayerCommon.txt     # 三自机公共实现（更新弹、射击、Bomb）
      TSLSR_Reimu/               # 博丽灵梦（追踪符札 + 阴阳玉）
      TSLSR_Marisa/              # 雾雨魔理沙（星弹 + 侧激光）
      TSLSR_Aya/                 # 射命丸文（风刃 + 纸片）
    stages/
      Stage1Main.txt             # 第 1 面公共实现（道中 A/B、中 Boss、Boss 流程）
      Stage2Main.txt             # 第 2 面公共实现（电车轨道 / 站台）
      Stage3Main.txt             # 第 3 面公共实现（百货店 / 咖啡馆）
      Stage4Main.txt / Stage5Main.txt / Stage6Main.txt   # 第 4~6 面公共实现
      StageExtraMain.txt         # Extra 关公共实现（白天空街 / 电车）
      StageCommon.txt            # 第 4~6 面共用：缩放、文字/对话、Boss 场景、关卡骨架
      Stage<面>_<难度>_<自机>.dnh # 主线每面 12 个入口（由 gen_stage_wrappers.py 生成）
      StageExtra_<自机>.dnh       # Extra 3 个入口（由 gen_extra_wrappers.py 生成）
      TestStage.dnh              # 旧机制测试舞台
    bosses/akato/
      AkatouCommon.txt           # 阿灯 Boss 公共实现（非符 1/符卡 1/非符 2/终符/中 Boss）
      TSLSR_Akatou_*_<难度>.dnh  # 各阶段 × 难度入口（由 gen_boss_wrappers.py 生成）
    bosses/suzuno/
      SuzunoCommon.txt           # 铃野 Boss 公共实现（第 2 面）
      TSLSR_Suzuno_*_<难度>.dnh  # 各阶段 × 难度入口（由 gen_suzuno_wrappers.py 生成）
    bosses/ruri/
      RuriCommon.txt             # 琉璃 Boss 公共实现（第 3 面）
      TSLSR_Ruri_*_<难度>.dnh    # 各阶段 × 难度入口（由 gen_ruri_wrappers.py 生成）
    bosses/rudko/ tomori/ nagaaki/   # 第 4~6 面 Boss（铅子 / 灯守 / 长明）公共实现与入口
    bosses/hirukari/
      HirukariCommon.txt         # Extra Boss 昼灯（5 阶段：非符1/符卡A/符卡B/非符2/终符）
      TSLSR_Hirukari_*.dnh       # 5 个阶段入口（由 gen_extra_wrappers.py 生成）
    bosses/BossScaffold.txt      # 第 4~6 面 Boss 共用骨架（缩放、事件、得分/掉落、开场/收尾）
    bosses/test/                 # 旧测试 Plural
    enemies/                     # 各面敌机与 Boss 占位图
    shots/                       # 第 1 面弹幕表与弹图
    system/TSLA_State.txt        # 持久状态/存档接口（Extra 解锁、碎片进度；文件 script/TSLSR/save_tslsr.dat）
    system/TSLA_Items.txt        # 自定义掉落道具 TDropItem（自绘 20x20 贴图、落下/拾取/自动收取）
    items/item_*.png             # 火力/点数/残机碎片/符卡碎片 20x20 贴图
    sound/
      SoundCommon.txt            # 音频公共接口：PlayBgmNum / StopBgmNum / PlaySeName / PlayJingleName
      bgm/bgm01..18.ogg          # 18 首 BGM（MuseScore4 由 game/bgm_project/*.musicxml 导出；内容长 = bar*(4+32)（17:24），之后另有 3s 尾音；PlayBgmNum 的循环秒按内容长设定）
      se/se_*.wav                # 28 个音效 + 7 个环境音（se_env_*，v1 程序合成版 WAV）
      jingle/j_*.wav             # 4 条短乐句（v1 程序合成版 WAV）
    tests/square_spell/          # 方形弹机制测试符卡（旧，保留）
  tools/
    deploy_dev.ps1               # 部署到本地引擎；把 .dnh 与代码型 .txt 转成 UTF-16LE
    validate_dnh.py              # 无窗口静态验证脚本
    gen_stage1_assets.py         # 第 1 面/三自机占位素材生成脚本
    gen_stage2_assets.py         # 第 2 面敌机/Boss 占位素材生成脚本
    gen_stage3_assets.py         # 第 3 面敌机/Boss 占位素材生成脚本
    gen_boss_wrappers.py         # 生成阿灯各阶段×难度入口 .dnh
    gen_suzuno_wrappers.py       # 生成铃野各阶段×难度入口 .dnh
    gen_ruri_wrappers.py         # 生成琉璃各阶段×难度入口 .dnh
    gen_rudko_wrappers.py / gen_tomori_wrappers.py / gen_nagaaki_wrappers.py
    gen_extra_wrappers.py        # 生成 Extra 舞台入口与昼灯阶段入口
    gen_stage4_assets.py / gen_stage5_assets.py / gen_stage6_assets.py / gen_extra_assets.py
    gen_music_placeholders.py    # 生成 BGM/SE/短乐句占位 WAV（与 SoundCommon 的 BPM 表同步）
    gen_music_formal.py          # 生成 v1 正式 BGM 主带（.music_build WAV → ffmpeg 转 OGG）与正式 SE/短乐句
    gen_bgm_v2.py                # 生成 BGM v2（东方风格编曲；覆盖 sound/bgm/*.ogg）
    gen_bgm_v3.py                # 生成 BGM v3（正式候选：前奏 4 小节 + 循环 32 小节（17 号 24），44.1kHz 立体 OGG）
    gen_stage_wrappers.py        # 生成第 1 面各难度×自机入口 .dnh
    gen_*.py                     # 其他占位素材生成脚本（不是游戏运行时的一部分）
```

## 本地部署与运行

1. 确认本地 Danmakufu 引擎位于 `_danmakufu/engine/th_dnh_ph3/`。
2. 运行部署脚本：

   ```powershell
   pwsh game/tools/deploy_dev.ps1
   ```

   它会把 `game/TSLSR/` 复制到引擎的 `script/TSLSR/`；**并把三自机（`players/TSLSR_Reimu|Marisa|Aya`，含 Extra 变体）与测试自机复制到 `script/player/`**（引擎只从 `script/player/` 下扫描可用自机，按 `#ID` 与文件名匹配）；所有 `.dnh` 与代码型 `.txt` 从 UTF-8 转成 UTF-16LE，`*shotdata.txt` 保持原样。
3. 启动引擎，在 Package 菜单里选择包 `東方灯街録 ～ The Street That Remembers`。
4. 当前标题菜单：
   - `Game Start`：选自机（灵梦 / 魔理沙 / 文）→ 选难度（Easy / Normal / Hard / Lunatic）→ 第 1 面「城郊煤气灯街」。
   - `Extra Start (locked)`：未解锁（占位）。
   - `Quit`：退出包。
   - 关卡中 Esc 打开暂停菜单（Resume / Return to Title，带确认）；Game Over 可选 Continue / Return to Title；通关显示 Stage Clear 后回标题。
5. 关卡流程：第 1 面（阿灯）→ 第 2 面（铃野）→ 第 3 面（琉璃）→ 第 4 面（铅子）→ 第 5 面（灯守）→ 第 6 面（长明，道中 B 40s）；每面 Stage Clear 后自动进入下一面，第 6 面 Clear 后回标题。Normal 以上不使用 Continue 通关第 6 面后，本次标题菜单的 Extra Start 解锁（Extra：45s 道中 → 昼灯五阶段，初始残机 3 / Bomb 2 / 火力 400，无 Continue，掉落全为点数）。


### 三自机与设计稿的对应

| 角色 | 通常 / 低速移速 | 火力形态（100 / 200 / 300 / 400） | Bomb |
|---|---|---|---|
| 博丽灵梦 | 4.2 / 1.9 | 2~4 列追踪符札 + 2~4 阴阳玉 | 灵符「梦想封印」清 240px 敌弹，8 光玉 ×200 |
| 雾雨魔理沙 | 4.6 / 2.0 | 3/5/5/7-way 星弹，300 起加 2 侧激光 | 恋符「Master Spark」清前方 300px，20 段 ×100 |
| 射命丸文 | 5.0 / 2.2 | 3/4/5/5-way 风刃 + 2/2/3/4 纸片 | 风符「天狗道」清 280px 敌弹，14 段 ×100 |

自机弹单发伤害是按设计 DPS 目标（420 / 500 / 450）反推的初稿，待实机校准。
低速时灵梦锁定 Boss 方向收束、魔理沙/文收束扇面。

### 阿灯 Boss 与难度

- 因为引擎没有内建难度值，每个「阶段 × 难度」各有一个入口 `.dnh`（只设置 `gDifficulty/gPhase/gMidboss` 后 `#include AkatouCommon.txt`）。这些入口由 `game/tools/gen_boss_wrappers.py` 生成，请勿手改生成文件。
- 阶段 HP/时限、组内缩放、终符缩放已按设计稿 7.0 / 1.4 实现；弹幕母题是占位简化版（例如终符尚未做收束形态）。

## 编码约定（重要）

Danmakufu ph3 [.1 pre6a open] 的脚本读取器使用 **UTF-16LE 或 Shift_JIS**，不支持 UTF-8。本仓库的 `.dnh` 源文件保持 **UTF-8** 便于编辑，部署脚本负责转换成 UTF-16LE（带 BOM）。代码型 `.txt`（`#include` 的公共实现）同理。不要把经过反向转换的 UTF-16LE 文件直接提交回源码树。

`title_bg.png` / 角色 / 敌机 / 弹幕等图片都是**程序生成的占位素材**，之后会替换成原创美术；不要使用 TH07 或旧 AgSTG 示例的资源。

## 无窗口验证

不使用游戏窗口测试。当前可用的无窗口验证：

```powershell
python game/tools/validate_dnh.py --deployed
```

检查项：脚本头、`#ScriptVersion[3]`、括号平衡、已知 ph3 API 函数名、资源/弹幕贴图引用、部署后编码等。它不会运行 Danmakufu。

后续无窗口验证会继续扩展：例如对弹幕发射时刻表、数量、可读性做独立仿真。

## 当前状态（2026-12-17）

- 已有：标题/选自机/选难度流程、三自机（Extra 用初始资源变体）、第 1~6 面道中 A/B 与中 Boss / Boss 四阶段（阿灯 / 铃野 / 琉璃 / 铅子 / 灯守 / 长明，各难度入口）、Extra 关（白天空街 / 电车 + 昼灯五阶段）、符卡夺取判定与得分/掉落（按 7.0 表；关卡 HP 倍率 0.90 / 0.95 / 1.00 / 1.05 / 1.10 / 1.20；夺取基础分逐面递增至 6 面 600,000・900,000；Extra 符卡 A/B 各 1,000,000、终符 1,500,000，掉落全点数）、碎片系统（残机碎片 5→残机+1、符卡碎片 3→Bomb+1；新局清零，状态存 `script/TSLSR/save_tslsr.dat`）、Extra 解锁落盘（同一存档：Normal+ 不用 Continue 通关第 6 面后永久解锁）、8.4 三自机结局文本、Extra 结局与 Staff 画面（占位）、开场标题卡与线索字幕、六面+Boss 战前/败北对话（按自机区分，Z 继续 / X 跳过）、自制暂停 / Game Over（主线 Continue；Extra 无 Continue）/ Stage Clear 画面、Stage Clear 后自动进下一面、占位素材。
- 音频（M-A + M-B 接线）：`sound/SoundCommon.txt` + 占位 WAV 已接线：标题/选人/各面道中与 Boss BGM 切换、暂停、Stage Clear / Game Over / Extra 解锁短乐句、自机射击/Bomb/中弹/道具 SE、菜单/对话/暂停 SE、Boss 符卡宣言/夺取成功/失败/最后 10 秒警告（`TBossWarnTimer`）/阶段结束 SE、敌机击破（小/中）、中 Boss 退场、Stage Start 音。尚未接线：擦弹 SE（`GetGraze` 不在自机脚本绑定里）、敌机射击 SE（P1，需限流）、环境音（P1）、Stage Clear 后回标题时的曲目收尾细节；正式 BGM/SE 替换待 M-B~M-D。
- 美术（本地 Unsloth FLUX.2 文生图 API + `bgremove -m isnet-anime` 抠透明底）：`title_bg.png`（Titl_Key）、7 张背景（`stages/stage1..6_bg.png` + `stageextra_bg.png`，各面 `TStage` 优先级 10 画面）、3 自机立绘母版 + 选人图标(256×256) + 64×64 立绘 sprite、7 Boss 立绘 + 64×64 sprite、第 1 面敌机 wick/lantern 已入库；源图在 `game/art_sourse/`；其余 12 敌机在生成中。
- 美术补充：3 自机背身游戏内 sprite（`reimu/marisa/aya_test.png` 64×64 背面视角）、4 张结局 CG（`cg/end_reimu|marisa|aya|extra.png` 640×480，`ShowEnding`/`ShowExtraEnding` 背景改用 CG）、标题菜单金色选中高亮条（`ui/buton_high.png` + `objHilite`）、7 形态敌弹套重绘（`shots/stage1_bullet.png`）、符卡 HUD 金线条（`ui/hudbar.png`）；14 敌机全部新图（见上）；标题、选人、选难度、Game Over、暂停 5 个菜单都加了金色选中高亮条（`objHilite`）。
- 尚未接入：正式美术剩余部分（其余 12 敌机、对话立绘显示、AI 弹幕/UI 程序绘制）；正式 BGM/SE 已用 MuseScore 导出曲（SE 仍是合成版）、数值校准（需实机反馈）。
- Options 菜单：标题菜单新增 `Options`（操作说明页；引擎无音量脚本接口所以不做音量项）。
- Extra 解锁演出：Normal+ 未用 Continue 通关第 6 面时，在 Stage Clear 前弹出「Extra Start 已开放 / 白天的街在灯影里浮现……」文字页（`ShowUnlockNotice`，Z 继续 / 3 秒自动）+ `j_unlock`。
- 转场淡入：`SoundCommon.txt` 的 `TFadeIn()` 用 8×8 纯黑图（`ui/black.png`）做全屏黑幕 15 帧淡出（遮挡层优先级 90）；标题/选人/选难度/Replay/Options/无 Replay 提示/Stage Clear/Game Over/结局/Extra 结局/Staff/解锁演出/进关都已挂上。
- 转场淡出：`TFadeOut()`（画面 → 黑 15 帧，优先级 92）加在 12 个画面/进关函数的开头，与 `TFadeIn` 组成完整黑场转场。
- 符卡 HUD 美化：`THudSpell` 顶部加半透明黑条（alpha 120）+ 符卡名 + 右侧 `TIME xx s`；剩余 ≤10 秒时秒数变红。
- 文字底板：`SoundCommon.txt` 的 `MakePanel(x0,y0,x1,y1,alpha)`（半透明黑底板，优先级 21）已加到 Stage Clear、Game Over、三自机结局、Extra 结局、Staff、Options、Extra 解锁演出、对话框（`ShowDialogueLine`）、结局行（`ShowEndingLine`）与战中标语（`TBossTaunt`）。
- 标题光晕：`ui/glow.png`（48×48 暖色径向光晕）+ 包脚本 `task TTitleGlow`——两枚光晕在标题画面缓慢浮动/呼吸（优先级 22，`gTitleFx` 离开标题时自动结束并删除）。
- 收尾打磨：Stage Clear 加分隔行「——————— End ———」；Game Over 加副标「—— 残机耗尽了 ——」与半透明底板；暂停画面加半透明底板（170,100–470,300，alpha 150）；通关结局后（Staff 前）播 `j_allclear`（约 70 帧）。
- 实机修正（全部已做）：SetDestRect 语义为 (x,y,宽,高) 已全局修正（MakePanel/金高亮条/符卡 HUD 条/对话立绘/道具）；对话立绘置于左右两侧（自机左 x=24 / Boss 右 x=376，240×240，BLEND_ALPHA）；敌机开火限定在自机可达窗口 `x24..616,y24..440`；追踪弹 `THomingShot` 加 420 帧寿命、昼灯 delay 弹 life 280；Boss sprite 改全身 64×64；新增右上计分板 `TStageHud`（SCORE/残机/符卡/GRAZE/POWER）；BGM 从 WAV 母带重编码为 libvorbis 44.1k 立体 OGG（MuseScore 导出的 Opus 引擎不认）；BGM/WAV 母带保留在 `game/bgm_project/`（用户归档）。
- 最终打磨：`ui/panell.png` 640×480 装饰框面板（金边+边角纹）并入 `MakePanel`；Replay 列表高亮条；`ShowUnlockNotice` 改为 Extra 白昼街背景淡入→文字→淡出演出；7 个 Boss 的符卡1/终符开始各加一句战中台词（TBossTaunt）；`game/tools/art_manifest.csv` 资产来源清单建立。
- 不做（引擎/接口限制）：表情差分（Unsloth 文生图 API 无 img2img/参考图接口，每位角色保留 1 张立绘）；对话打字机（无字符串截取绑定）；Options 音量项（无音量脚本 API）。
- 打字机逐字效果：引擎脚本绑定里没有字符串截取函数（只有 TrimString/SplitString 等），暂未实现。
- Boss 战中台词：`SoundCommon.txt` 的 `TBossTaunt(line)`（底部一行约 4 秒）；7 个 Boss 在非符 2 开场各插一句（阿灯/铃野/琉璃/铅子/灯守/长明/昼灯）。
- Replay：标题菜单新增 `Replay`（列表用 `LoadReplayList/GetValidReplayIndices/GetReplayInfo`，Z 播放 / X 返回）；通关后（Staff 之后）调用 `Default_ReplaySaveScene.txt` 保存录像；等阶索引编码 `stage*10+难度`（Extra 为 70），回放时由 `REPLAY_STAGE_INDEX_LIST` 解出起始关与难度、由 `REPLAY_PLAYER_NAME` 解出自机，按 `SetStageReplayFile` 逐关回放。
- Boss 符卡 HUD：`SoundCommon.txt` 新增 `THudSpell(符卡名, 时限秒)`（顶部自绘符卡名 + 每秒刷新的剩余秒数）与统一入口 `TBossSpellStart(EN名, HL名, 秒)`（StartSpell + 宣言 SE + HUD + 最后 10 秒警告），7 个 Boss 公共实现的 15 个符卡/终符阶段已全部改用。
- 对话/结局文字字号改为 15、左边距 26（长台词不再超出 640 宽的屏幕）。
- 掉落道具已切换为自定义实现（`system/TSLA_Items.txt` 的 `TDropItem`）：火力/点数/残机碎片/符卡碎片 20×20 自绘贴图（`items/`），自动落下、靠近 30px 拾取、超时/出底自动收取；火力满 400 时改 +1000 分；点数按难度 PointValue（E5000/N10000/H15000/L20000）。
- 音频余项（已接）：敌机射击 SE（各敌机开火处）、环境音循环（`TEnvLoop`：1 面灯罩风 se_env_lamp / 2 面电车铃 se_env_train / 3 面玻璃 se_env_glass / 4 面印刷机 se_env_press / 5 面神社铃 se_env_shrine / 6 面街风 se_env_wind / Extra 白昼鸟 se_env_bird）、擦弹 SE（自机 `@MainLoop` 监听 `GetGraze` 增加时播 `se_graze`）。
- Stage Clear 画面已显示：分数 / 擦弹 / 用时、残机碎片 x/5 与符卡碎片 x/3（存档里的进度）、本局符卡夺取数（`spellGet`）、本局用过 Continue 时的 `Continued` 标记。
- Stage Clear 画面显示分数、擦弹数、用时（`GetScore / GetGraze / GetStageTimeF`）；道中 B 结束到 Boss 前会清空残留敌弹。
- 这些都是初版代码；按项目约定，未进行实机窗口验证。
- 下一步：实机验证第 1 面流程与三自机手感，按实测校准数值；再补对话、碎片与结算。
- 不要将 `_danmakufu/`（引擎、教程、官方文档）纳入 GitHub 仓库；发布包只包含本 `game/` 和文档。
