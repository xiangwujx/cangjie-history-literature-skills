# 仓颉 Skill 库 · 历史学与文学

本仓库按「一册一书」组织：每本书一个 `books/` 目录，内含若干 `skills/<slug>/SKILL.md` 可执行方法论卡，另附书目框架、文本边界与索引。

- **学科范围**：历史学、文学、考古学与文化遗产三科合一库（考古学与文化遗产卷为 2026-12-24 起并入的第三卷）。前者侧重史料批判、史观辨识与长时段结构；后者侧重文本层级、叙事技术与阐释边界。两科共享一条底线：一切结论须能指回具体文本、版本或史料出处。
- **卡片格式**：RIA++（R 原著锚点转述／I 方法论骨架／A1 原著应用／A2 触发场景／E 执行步骤／B 边界与使用纪律）。
- **底本口径**：源稿为「名著简牍」解析稿（同名 `.md`/`.docx` 取 `.md`）；解析稿中的引文与页码若未逐字核验，一律标【转述·推断】，卡片不代其作逐字引用。

本文件末尾的「规模总表」由 `tools/build_catalog.py` 生成，逐册蒸馏后由 `tools/mkbook.py` 回写状态列。

## 维护

```bash
cd C:\cj\histlit
python tools/build_catalog.py          # 重建书目与规模总表（首次或源稿变动时）
python tools/checkdata.py p001 p002    # 校验卡组 JSON 字段与 related 指向
python tools/mkbook.py p001            # 生成该册 README / SKILL-INDEX / SKILL.md 并回写状态列
git add -A && git commit -m "…" && git push
```

工具分工：`tools/catalog.json` 为唯一书目源（idx / dir / label / author / title / subject / src）；`tools/data/<pNNN>.json` 为卡组数据；`books/<dir>/` 为产物目录。生成器只替换 README 中的「待蒸馏」串，标签含「、」或空格差异的行需手工补写状态。

## 规模总表

源稿为「名著简牍·历史学」与「名著简牍·文学」两目录（同名 .md/.docx 取 .md），合并去重后共 **77 册**：历史学 41 册、文学 36 册。按一册一书蒸馏，卡片格式沿用 RIA++。

| # | 学科 | 书目 | 状态 | 目录 |
|---|---|---|---|---|
| 001 | 历史学 | 伊曼努尔·沃勒斯坦《现代世界体系》 | 已蒸馏 7 张 | `books/p001-xian-dai-shi-jie-ti-xi/` |
| 002 | 历史学 | 余英时《历史与思想》 | 已蒸馏 7 张 | `books/p002-li-shi-yu-si-xiang/` |
| 003 | 历史学 | 余英时《士与中国文化》 | 已蒸馏 7 张 | `books/p003-shi-yu-zhong-guo-wen-hua/` |
| 004 | 历史学 | 入江昭《全球史与跨国史》 | 已蒸馏 7 张 | `books/p004-quan-qiu-shi-yu-kua-guo-shi/` |
| 005 | 历史学 | 加藤祐三等《亚洲与欧美世界》 | 已蒸馏 7 张 | `books/p005-ya-zhou-yu-ou-mei-shi-jie/` |
| 006 | 历史学 | 卜正民《哈佛中国史》 | 已蒸馏 7 张 | `books/p006-ha-fo-zhong-guo-shi/` |
| 007 | 历史学 | 司马光《资治通鉴》 | 已蒸馏 7 张 | `books/p007-zi-zhi-tong-jian/` |
| 008 | 历史学 | 司马迁《史记》 | 已蒸馏 7 张 | `books/p008-shi-ji/` |
| 009 | 历史学 | 吕思勉《中国通史》 | 已蒸馏 7 张 | `books/p009-zhong-guo-tong-shi/` |
| 010 | 历史学 | 埃里克·霍布斯鲍姆《年代四部曲》 | 已蒸馏 7 张 | `books/p010-nian-dai-si-bu-qu/` |
| 011 | 历史学 | 埃里克·霍布斯鲍姆《极端的年代》 | 已蒸馏 7 张 | `books/p011-ji-duan-de-nian-dai/` |
| 012 | 历史学 | 塞巴斯蒂安·康拉德《什么是全球史？》 | 已蒸馏 7 张 | `books/p012-shen-me-shi-quan-qiu-shi-/` |
| 013 | 历史学 | 威廉·麦克尼尔《西方的兴起》 | 已蒸馏 7 张 | `books/p013-xi-fang-de-xing-qi/` |
| 014 | 历史学 | 安托万·普罗斯特《历史学十二讲》 | 已蒸馏 7 张 | `books/p014-li-shi-xue-shi-er-jiang/` |
| 015 | 历史学 | 崔瑞德、费正清《剑桥中国史》 | 已蒸馏 7 张 | `books/p015-jian-qiao-zhong-guo-shi/` |
| 016 | 历史学 | 希罗多德《历史》 | 已蒸馏 7 张 | `books/p016-li-shi/` |
| 017 | 历史学 | 托尼·朱特《战后欧洲史》 | 已蒸馏 7 张 | `books/p017-zhan-hou-ou-zhou-shi/` |
| 018 | 历史学 | 斯塔夫里阿诺斯《全球通史》 | 已蒸馏 7 张 | `books/p018-quan-qiu-tong-shi/` |
| 019 | 历史学 | 斯蒂芬·茨威格《人类群星闪耀时》 | 已蒸馏 7 张 | `books/p019-ren-lei-qun-xing-shan-yao-shi/` |
| 020 | 历史学 | 比尔·布莱森《万物简史》 | 已蒸馏 7 张 | `books/p020-wan-wu-jian-shi/` |
| 021 | 历史学 | 沟口雄三《中国前近代思想的演变》 | 已蒸馏 7 张 | `books/p021-zhong-guo-qian-jin-dai-si-xiang-de-yan-bian/` |
| 022 | 历史学 | 海登·怀特《元史学：十九世纪欧洲的历史想象》 | 已蒸馏 7 张 | `books/p022-yuan-shi-xue--shi-jiu-shi-ji-ou-zhou-de-li-shi-xiang-xiang/` |
| 023 | 历史学 | 爱德华·吉本《罗马帝国衰亡史》 | 已蒸馏 7 张 | `books/p023-luo-ma-di-guo-shuai-wang-shi/` |
| 024 | 历史学 | 爱德华·霍列特·卡尔《历史是什么？》 | 原7张已删除，待重蒸馏 | `books/p024-li-shi-shi-shen-me/` |
| 025 | 历史学 | 王家范《中国历史通论》 | 原9张已删除，待重蒸馏 | `books/p025-zhong-guo-li-shi-tong-lun/` |
| 026 | 历史学 | 王家范《百年颠沛与千年往复》 | 原8张删7张，保留1张 | `books/p026-bai-nian-dian-pei-yu-qian-nian-wang-fu/` |
| 027 | 历史学 | 田余庆《东晋门阀政治》 | 已蒸馏 8 张 | `books/p027-dong-jin-men-fa-zheng-zhi/` |
| 028 | 历史学 | 米歇尔·德·塞尔托《历史的书写》 | 已蒸馏 7 张 | `books/p028-li-shi-de-shu-xie/` |
| 029 | 历史学 | 约克·阿克维德《动物眼中的人类史》 | 已蒸馏 7 张 | `books/p029-dong-wu-yan-zhong-de-ren-lei-shi/` |
| 030 | 历史学 | 罗宾·乔治·柯林武德《历史的观念》 | 已蒸馏 8 张 | `books/p030-li-shi-de-guan-nian/` |
| 031 | 历史学 | 肯尼斯·彭慕兰《大分流》 | 已蒸馏 7 张 | `books/p031-da-fen-liu/` |
| 032 | 历史学 | 葛兆光《中国思想史》 | 已蒸馏 7 张 | `books/p032-zhong-guo-si-xiang-shi/` |
| 033 | 历史学 | 费尔南·布罗代尔《地中海史》 | 已蒸馏 7 张 | `books/p033-di-zhong-hai-shi/` |
| 034 | 历史学 | 贾雷德·戴蒙德《枪炮、病菌与钢铁》 | 已蒸馏 7 张 | `books/p034-qiang-pao--bing-jun-yu-gang-tie/` |
| 035 | 历史学 | 赫伯特·巴特菲尔德《历史的辉格解释》 | 已蒸馏 7 张 | `books/p035-li-shi-de-hui-ge-jie-shi/` |
| 036 | 历史学 | 赫尔曼·保罗《过去是什么：历史理论的关键问题》 | 已蒸馏 7 张 | `books/p036-guo-qu-shi-shen-me--li-shi-li-lun-de-guan-jian-wen-ti/` |
| 037 | 历史学 | 钱穆《国史大纲》 | 已蒸馏 7 张 | `books/p037-guo-shi-da-gang/` |
| 038 | 历史学 | 阿诺德·汤因比《历史研究》 | 已蒸馏 7 张 | `books/p038-li-shi-yan-jiu/` |
| 039 | 历史学 | 陈寅恪《隋唐制度渊源略论稿》 | 已蒸馏 7 张 | `books/p039-sui-tang-zhi-du-yuan-yuan-lve-lun-gao/` |
| 040 | 历史学 | 马克·布洛赫《历史学家的技艺》 | 已蒸馏 7 张 | `books/p040-li-shi-xue-jia-de-ji-yi/` |
| 041 | 历史学 | 黄仁宇《中国大历史》 | 已蒸馏 7 张 | `books/p041-zhong-guo-da-li-shi/` |
| 042 | 文学 | 但丁·阿利吉耶里《神曲》 | 已蒸馏 7 张 | `books/p042-shen-qu/` |
| 043 | 文学 | 列夫·尼古拉耶维奇·托尔斯泰《战争与和平》 | 已蒸馏 7 张 | `books/p043-zhan-zheng-yu-he-ping/` |
| 044 | 文学 | 刘慈欣《三体全集》 | 已蒸馏 7 张 | `books/p044-san-ti-quan-ji/` |
| 045 | 文学 | 加西亚·马尔克斯《百年孤独》 | 已蒸馏 7 张 | `books/p045-bai-nian-gu-du/` |
| 046 | 文学 | 奥诺雷·德·巴尔扎克《人间喜剧》 | 已蒸馏 7 张 | `books/p046-ren-jian-xi-ju/` |
| 047 | 文学 | 威廉·莎士比亚《哈姆雷特》 | 已蒸馏 7 张 | `books/p047-ha-mu-lei-te/` |
| 048 | 文学 | 威廉·莎士比亚《李尔王》 | 已蒸馏 7 张 | `books/p048-li-er-wang/` |
| 049 | 文学 | 川端康成《雪国》 | 已蒸馏 7 张 | `books/p049-xue-guo/` |
| 050 | 文学 | 弗朗茨·卡夫卡《变形记》 | 已蒸馏 7 张 | `books/p050-bian-xing-ji/` |
| 051 | 文学 | 文聘元《西方文学简史》 | 已蒸馏 7 张 | `books/p051-xi-fang-wen-xue-jian-shi/` |
| 052 | 文学 | 施耐庵《水浒传》 | 已蒸馏 7 张 | `books/p052-shui-hu-zhuan/` |
| 053 | 文学 | 曹雪芹《红楼梦》 | 已蒸馏 7 张 | `books/p053-hong-lou-meng/` |
| 054 | 文学 | 沈从文《边城》 | 已蒸馏 7 张 | `books/p054-bian-cheng/` |
| 055 | 文学 | 爱德华·摩根·福斯特《小说面面观》 | 已蒸馏 7 张 | `books/p055-xiao-shuo-mian-mian-guan/` |
| 056 | 文学 | 米格尔·德·塞万提斯《堂吉诃德》 | 已蒸馏 7 张 | `books/p056-tang-ji-he-de/` |
| 057 | 文学 | 紫式部《源氏物语》 | 已蒸馏 7 张 | `books/p057-yuan-shi-wu-yu/` |
| 058 | 文学 | 约翰·沃尔夫冈·冯·歌德《浮士德》 | 已蒸馏 7 张 | `books/p058-fu-shi-de/` |
| 059 | 文学 | 维克多·雨果《悲惨世界》 | 已蒸馏 7 张 | `books/p059-bei-can-shi-jie/` |
| 060 | 文学 | 罗曼·英加登《文学的艺术作品》 | 已蒸馏 7 张 | `books/p060-wen-xue-de-yi-shu-zuo-pin/` |
| 061 | 文学 | 罗贯中《三国演义》 | 已蒸馏 7 张 | `books/p061-san-guo-yan-yi/` |
| 062 | 文学 | 荷马《伊利亚特》 | 已蒸馏 7 张 | `books/p062-yi-li-ya-te/` |
| 063 | 文学 | 荷马《奥德赛》 | 已蒸馏 7 张 | `books/p063-ao-de-sai/` |
| 064 | 文学 | 莫言《蛙》 | 已蒸馏 7 张 | `books/p064-wa/` |
| 065 | 文学 | 詹姆斯·乔伊斯《尤利西斯》 | 已蒸馏 7 张 | `books/p065-you-li-xi-si/` |
| 066 | 文学 | 让-雅克·卢梭《忏悔录》 | 已蒸馏 7 张 | `books/p066-chan-hui-lu/` |
| 067 | 文学 | 诺斯罗普·弗莱《批评的解剖》 | 已蒸馏 7 张 | `books/p067-pi-ping-de-jie-pou/` |
| 068 | 文学 | 豪尔赫·路易斯·博尔赫斯《小径分岔的花园》 | 已蒸馏 7 张 | `books/p068-xiao-jing-fen-cha-de-hua-yuan/` |
| 069 | 文学 | 费奥多尔·陀思妥耶夫斯基《卡拉马佐夫兄弟》 | 已蒸馏 7 张 | `books/p069-ka-la-ma-zuo-fu-xiong-di/` |
| 070 | 文学 | 费奥多尔·陀思妥耶夫斯基《罪与罚》 | 已蒸馏 7 张 | `books/p070-zui-yu-fa/` |
| 071 | 文学 | 赫尔曼·黑塞《德米安：彷徨少年时》 | 已蒸馏 7 张 | `books/p071-de-mi-an--pang-huang-shao-nian-shi/` |
| 072 | 文学 | 赫西俄德《工作与时日》 | 已蒸馏 7 张 | `books/p072-gong-zuo-yu-shi-ri/` |
| 073 | 文学 | 赫西俄德《神谱》 | 已蒸馏 7 张 | `books/p073-shen-pu/` |
| 074 | 文学 | 阿尔贝·加缪《局外人》 | 已蒸馏 7 张 | `books/p074-ju-wai-ren/` |
| 075 | 文学 | 韦勒克、沃伦《文学理论》 | 已蒸馏 7 张 | `books/p075-wen-xue-li-lun/` |
| 076 | 文学 | 马塞尔·普鲁斯特《追忆似水年华》 | 已蒸馏 7 张 | `books/p076-zhui-yi-shi-shui-nian-hua/` |
| 077 | 文学 | 鲁迅《呐喊》 | 已蒸馏 7 张 | `books/p077-na-han/` |

**合计（历史学＋文学卷）**：77 册已建档（p024待重蒸馏），共 **456 张 SKILL.md**（历史学 41 册 204 张；文学 36 册 252 张）。

## 考古学与文化遗产卷规模总表（15 册）

本卷为并入本库的第三个学科卷（2026-12-24 起），源稿为「名著简牍·考古学与文化遗产」目录（同名 .md/.docx 取 .md），去重后共 **15 册**；上表「历史学＋文学」77 册不因本卷改动。

| # | 学科 | 书目 | 状态 | 目录 |
|---|---|---|---|---|
| 078 | 考古学与文化遗产 | 伊恩·霍德《阅读过去：当代考古学的诠释方法》 | 已蒸馏 7 张 | `books/p078-yue-du-guo-qu--dang-dai-kao-gu-xue-de-quan-shi-fang-fa/` |
| 079 | 考古学与文化遗产 | 保罗·巴恩（编）《剑桥插图考古史》 | 已蒸馏 7 张 | `books/p079-jian-qiao-cha-tu-kao-gu-shi/` |
| 080 | 考古学与文化遗产 | 刘莉、陈星灿《中国考古学：旧石器时代晚期至青铜时代早期》 | 已蒸馏 7 张 | `books/p080-zhong-guo-kao-gu-xue--jiu-shi-qi-shi-dai-wan-qi-zhi-qing-to/` |
| 081 | 考古学与文化遗产 | 夏鼐《考古学论文集》 | 已蒸馏 7 张 | `books/p081-kao-gu-xue-lun-wen-ji/` |
| 082 | 考古学与文化遗产 | 布鲁斯·特里格《考古学思想史》 | 已蒸馏 7 张 | `books/p082-kao-gu-xue-si-xiang-shi/` |
| 083 | 考古学与文化遗产 | 彼得·德鲁特《田野考古学导论》 | 已蒸馏 7 张 | `books/p083-tian-ye-kao-gu-xue-dao-lun/` |
| 084 | 考古学与文化遗产 | 爱德华·班宁《考古学家的实验室：考古证据分析》 | 已蒸馏 7 张 | `books/p084-kao-gu-xue-jia-de-shi-yan-shi--kao-gu-zheng-ju-fen-xi/` |
| 085 | 考古学与文化遗产 | 科林·伦福儒、保罗·巴恩《考古学：理论、方法与实践》 | 已蒸馏 7 张 | `books/p085-kao-gu-xue--li-lun--fang-fa-yu-shi-jian/` |
| 086 | 考古学与文化遗产 | 约翰·卡曼《考古学与遗产》 | 已蒸馏 7 张 | `books/p086-kao-gu-xue-yu-yi-chan/` |
| 087 | 考古学与文化遗产 | 罗德尼·哈里森等《遗产的未来：自然与文化遗产实践的比较路径》 | 已蒸馏 7 张 | `books/p087-yi-chan-de-wei-lai--zi-ran-yu-wen-hua-yi-chan-shi-jian-de-b/` |
| 088 | 考古学与文化遗产 | 莎伦·麦克唐纳（编）《博物馆研究手册》 | 已蒸馏 7 张 | `books/p088-bo-wu-guan-yan-jiu-shou-ce/` |
| 089 | 考古学与文化遗产 | 菲利普·巴克《考古发掘技术》 | 已蒸馏 7 张 | `books/p089-kao-gu-fa-jue-ji-shu/` |
| 090 | 考古学与文化遗产 | 詹姆斯·迪茨《被遗忘的小事：美国历史考古学》 | 已蒸馏 7 张 | `books/p090-bei-yi-wang-de-xiao-shi--mei-guo-li-shi-kao-gu-xue/` |
| 091 | 考古学与文化遗产 | 迈克尔·尚克斯、克里斯托弗·蒂利《重构考古学：理论与实践》 | 已蒸馏 7 张 | `books/p091-zhong-gou-kao-gu-xue--li-lun-yu-shi-jian/` |
| 092 | 考古学与文化遗产 | 马修·约翰逊《考古学理论导论》 | 已蒸馏 7 张 | `books/p092-kao-gu-xue-li-lun-dao-lun/` |

**合计（考古学与文化遗产卷）**：15 册已全部蒸馏，共 **105 张 SKILL.md**。

**全库合计**：**92 册、561 张 SKILL.md**（历史学 204＋文学 252＋考古学与文化遗产 105），十三库之外本库自成一体，累计项目总量 13036 张。
