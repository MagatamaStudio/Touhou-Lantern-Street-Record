# 東方灯街録 ～ The Street That Remembers

东方 Project 二次创作的**大正浪漫风纵版弹幕 STG**（同人弹幕游戏），使用 Danmakufu ph3 引擎脚本实现。
3 名自机、6 面主线 + Extra 关、7 名 Boss、符卡（Spell Card）系统、Extra 解锁、Replay、原创 BGM/SE、文生图立绘与结局 CG。

## 玩法与流程
- 标题：`Game Start / Extra Start / Replay / Options / Quit`
- 选人（灵梦 / 魔理沙 / 文）→ 选难度（Easy / Normal / Hard / Lunatic）
- 第 1~6 面：道中 A → 中 Boss → 道中 B → Boss（非符1 / 符卡1 / 非符2 / 终符）→ 关卡结算
- 通关结局（三自机结局 + Staff）→ 回放保存
- 通关第 6 面且难度 ≥ Normal、未使用 Continue → 解锁并落盘 **Extra Start**（白昼空街 + 昼灯五阶段 + Extra 结局）
- 符卡夺取判定、得分/掉落、残机碎片/符卡碎片（进度存 `save_tslsr.dat`）、Continue、暂停、Stage Clear 统计
- 操作：方向键移动，Z 射击/确认，X Bomb/取消，Shift 低速（显示判定点），Esc 暂停

## 目录结构
- `game/TSLSR/`：游戏本体（脚本 + 美术/音频/UI 素材）
  - `TSLSR_Package_Main.dnh`：主流程（标题/选人/选难度/结算/暂停/结局/Staff/Replay/Options）
  - `stages/`：关卡公共实现、每面主脚本、72 个难度×自机 wrapper、3 个 Extra wrapper
  - `bosses/`：7 名 Boss 的公共实现与各阶段 wrapper
  - `players/`：3 自机脚本（+共用 `TSLSR_PlayerCommon.txt`）、弹道数据、立绘/背身 sprite
  - `system/`：`TSLA_State`（存档/碎片）、`TSLA_Frags`、`TSLA_Items`（掉落道具）、`TSLA_System`（自定义 HUD 系统脚本）
  - `sound/`：`SoundCommon.txt`、`bgm/`（18 首 BGM，`bgmNN.wav`）、`se/`、`jingle/`
  - `enemies/ chare/ cg/ ui/ shots/ items/`：敌机/Boss sprite、对话立绘、结局 CG、UI 贴图、弹幕套、道具图标
- `game/tools/`：生成器与工具
  - `gen_*_wrappers.py`：关卡/Boss wrapper 生成
  - `gen_stage*_assets.py` / `gen_item_assets.py` / `gen_bullet_art.py` / `gen_ui_art.py`：素材程序绘制
  - `gen_music_formal.py` / `gen_bgm_v2.py` / `gen_bgm_v3.py` / `gen_musicxml.py`：BGM/SE 合成与 MuseScore MusicXML 生成
  - `gen_art_batch*.py`：本地 Unsloth FLUX.2 文生图批处理脚本（提示词表）
  - `art_manifest.csv`：美术资产来源清单
  - `deploy_dev.ps1`：部署到本地引擎副本（校验编码）
  - `validate_dnh.py`：脚本静态校验（~230 文件）
- `game/art_sourse/`：文生图源图（1024×1024 母版、抠图结果）
- `game/bgm_project/`：MuseScore MusicXML 乐谱（18 首）与导出母带（`.wav` 大文件本地归档，见 `.gitignore`）
- `game/README.md`：实现细节、目录说明与开发记录
- `taisho-lantern-street-design-v3.md`：主设计稿（世界观、角色、弹幕、Boss、UI 等）
- `taisho-lantern-street-music-design-v1.md`：音乐设计稿
- `游戏名.txt`：游戏名

## 运行方式
引擎 **东方弾幕风 ph3（Danmakufu ph3）** 不随本仓库分发（见 `.gitignore` 的 `_danmakufu/`）：
1. 获取 Danmakufu ph3（`th_dnh.exe` 等）
2. 将 `game/TSLSR/` 复制到引擎的 `script/TSLSR/`
3. 把 `game/TSLSR/players/TSLSR_Reimu|TSLSR_Marisa|TSLSR_Aya/` 复制到 `script/player/`（同时 `players/TSLSR_PlayerCommon.txt` → `script/player/`）
4. 运行 `th_dnh.exe` → 主菜单选 **Package** → 选「東方灯街録」包脚本即可
（`game/tools/deploy_dev.ps1` 是本地开发用的自动部署脚本，路径按本机环境编写，可参考其复制规则）

## 素材与致谢
- 脚本、关卡/Boss 编曲、音乐（18 首 BGM + SE + 短乐句）、UI/道具/弹幕贴图：本项目制作（程序合成/绘制）
- 立绘/背景/结局 CG：使用本地 **Unsloth Studio**（FLUX.2-klein-4B-GGUF 模型）文生图生成，`bgremove`（isnet-anime 抠图模型）去除背景，再裁切缩放（记录见 `game/tools/art_manifest.csv`）
- 乐谱工程：由 `gen_musicxml.py` 生成 MusicXML 4.0，经 **MuseScore Studio 4** 导出音频（母带在 `game/bgm_project/`）
- 引擎：**[东方弾幕风 ph3]** by james7132（NYSL 许可），本项目为其脚本二次开发；引擎本体、默认素材与第三方教程**不包含**在本仓库中
- 本作是 **东方 Project** 的二次创作同人游戏（非官方）；角色设定为本作原创的大正风再设计
- 本项目自有代码与素材未指定开源许可时默认保留所有权利；如需开源请自行补充 LICENSE

## 开发/校验
- `python game/tools/validate_dnh.py`：静态校验全部 `.dnh`/脚本（OK: no errors）
- 关卡 wrapper 等生成文件请用 `game/tools/gen_*_wrappers.py` 重新生成，勿手改

## 备注
- 本地 `dist/东方灯街录/` 为独立运行版（引擎精简副本 + 本作），含引擎二进制，未随仓库分发
- 本地 `_danmakufu/` 等为开发/第三方/个人旧物，已加入 `.gitignore`
