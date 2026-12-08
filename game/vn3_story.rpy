# ============================================================
#  VN3《光蚀之处》正文（由 tools/import_manuscript.js 从收口主稿生成）
#  真源：project.fluff.json 的 scenes/script；本文件为编译落地产物，勿手改。
#  可读文本 4538 行 → 积木 4573 块；主菜单 99 项，关系节点 36 项。
# ============================================================

# ---- 正文变量默认值（flags / items / know / rel）----
# 注：rel_* 仅作内部计数与界面展示，不参与任何结局判定；结局门控只认 commit_* 与物证 flag/item/know。
default commit_chen = 0
default commit_fang = 0
default commit_song = 0
default commit_zhou = 0
default flag_believe_fang = 0
default flag_believe_zhou = 0
default flag_chen_backed = 0
default flag_chen_busted = 0
default flag_chen_confession = 0
default flag_chen_list = 0
default flag_chen_secret = 0
default flag_chen_told_fang = 0
default flag_chen_told_zhou = 0
default flag_evidence_public = 0
default flag_fang_active = 0
default flag_fang_backup = 0
default flag_fang_friday = 0
default flag_fang_guard_note = 0
default flag_fang_hands = 0
default flag_fang_hidden = 0
default flag_fang_hides_ip = 0
default flag_fang_icu = 0
default flag_fang_knows_brother = 0
default flag_fang_paused = 0
default flag_fang_venue = 0
default flag_fang_watched = 0
default flag_group_calm = 0
default flag_group_search = 0
default flag_lin_guarantee = 0
default flag_lin_silent = 0
default flag_plan_on = 0
default flag_police_called = 0
default flag_song_backed = 0
default flag_song_home = 0
default flag_song_hospital = 0
default flag_song_injured = 0
default flag_song_saved = 0
default flag_song_shielded = 0
default flag_suspect_chen = 0
default flag_told_zhou_brother = 0
default flag_told_zhou_friday = 0
default flag_victims_first = 0
default flag_vigil_fang = 0
default flag_yuan_lead = 0
default flag_zhou_front = 0
default flag_zhou_takes_pc = 0
default item_box_photo = 0
default item_detonator_box = 0
default item_diary = 0
default item_friday_note = 0
default item_milk_tea = 0
default item_napkin_map = 0
default item_note_back = 0
default item_novel = 0
default item_novel_fang = 0
default item_novel_kept = 0
default item_patrol_map = 0
default item_photo_eye_pic = 0
default item_prediction_note = 0
default item_recording = 0
default item_song_draft = 0
default item_timeline = 0
default item_usb_zhou = 0
default know_abstract = 0
default know_abstract_lines = 0
default know_back_gate = 0
default know_brother_signal = 0
default know_cam_blind = 0
default know_chen_access = 0
default know_chen_envelope = 0
default know_chen_guilty = 0
default know_chen_hand = 0
default know_chen_key = 0
default know_chen_payday = 0
default know_chen_shiver = 0
default know_chen_sister = 0
default know_chen_sneeze = 0
default know_chen_strong = 0
default know_chen_threepm = 0
default know_chen_tissue = 0
default know_chen_training = 0
default know_chen_trapped = 0
default know_chen_trust = 0
default know_edu_bureau = 0
default know_entrance_locked = 0
default know_fang_crow = 0
default know_fang_usb = 0
default know_guard_name_li = 0
default know_guard_outline = 0
default know_guard_scent = 0
default know_handwriting_seed = 0
default know_ip_office = 0
default know_keyhole = 0
default know_lab_box = 0
default know_li_sketch = 0
default know_menu = 0
default know_menu_watch = 0
default know_nose = 0
default know_note = 0
default know_novel = 0
default know_old_route = 0
default know_patrol_gap = 0
default know_pen = 0
default know_scarf = 0
default know_scarf_reject = 0
default know_scarf_worn = 0
default know_song_breath = 0
default know_song_dream = 0
default know_song_pills = 0
default know_song_sees = 0
default know_song_ulcer = 0
default know_usb = 0
default know_watch = 0
default know_wrist = 0
default know_xuwen_classmate = 0
default know_xuwen_file = 0
default know_yuan_reason = 0
default know_yuan_undercover = 0
default know_zhou_cover = 0
default know_zhou_defend = 0
default know_zhou_excuse = 0
default know_zhou_mother = 0
default know_zhou_night = 0
default know_zhou_odd = 0
default know_zhou_polite = 0
default know_zhou_route_live = 0
default know_zhou_still = 0
default rel_chen = 0
default rel_fang = 0
default rel_song = 0
default rel_zhou = 0


# [vn3-wire] 舞台与配音接线由 tools/wire_vn3_stage.py 注入；重跑 build_story.ps1 会重新生成
# [vn3-wire] 注入内容：scene bg / vn3_stage_reset / vn3_focus / voice / vn3_bgm / vn3_bgm_stop
# [vn3-wire] wired voice=1786 focus=2437 scenes=48 cues=3 bgm=45 bgm_stop=8

# 由 FluffVN 兽人VN制作大师 生成 —— 100% 标准 Ren'Py 工程，可脱离 FluffVN 继续开发
# 游戏: 光蚀之处  外部版本: 1.28.6-Beta  内部版本: 20260006
# 分辨率: 1920x1080 (1080p, 16:9)


define ziyu = Character("周叙")
define chenlang = Character("陈朗")
define songci = Character("宋辞")
define fangyuan = Character("方远")
define linyuan = Character("林渊")
define principal = Character("贺明远")
define zheng = Character("郑老师")



label sc_61c62_CH1______:
    label ch1:  # 📍 标记点
        $ vn3_unlock_chapter("ch01")  # [vn3-progress] 章节解锁 ch01
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg station_night")  # [vn3-wire]
        $ vn3_bgm("campus")  # [vn3-wire] bgm:campus
    "长途车在国道边停住，车门一推开，吐出一股热气。夜雨刚收，站台上的水泥地还泛着湿，顶灯压下来，把积水照出一道一道的白。"
    "我拖下一只半旧的黑色行李箱。箱侧挂着块小木牌，烫金爪印，是兽人城市通行的那种行李牌；一路颠了八个小时，爪印磨得快看不清了。"
    $ vn3_show_cg("cg01")  # [vn3-cg] cg01
    $ persistent.vn3_cg.add("cg01")  # [vn3-cg] cg01
    "这儿的人开口都像半句半句往外蹦，轮到我，话反倒一次说全了。"
    "我没先找去学校的路线，先绕到站台背面那张城区图前，把四个出口的位置逐个记了下来。"
    "站台另一头过来个穿制服、戴大檐帽的巡站保安，手里拎着巡更棒，从我侧后方走过去，脚步没停。那是车站的人，不是学校里的。"
    "鞋还塞在行李箱里，站台太冷，我懒得弯腰，索性光脚踩上水泥地。"
    "图上一共标了四个出城的口子，我记完位置，这才转身找校门。"
    "校门是铁艺的，两根门柱顶着鹰头浮雕，那是校徽。门柱内侧立着一间玻璃岗亭，窗台下压着值班表，玻璃反光，看不清字。我经过时，顺手量了量两根门柱之间的宽度。"
    $ vn3_hide_cg("cg01")  # [vn3-cg] cg01
    "那宽度够开进一辆货车，我在心里默默记了下来。"
    "报到棚搭在校门里侧，红布长桌，摆了一排表格。桌后的教导主任是一头牛，胸前别着“主任”塑料胸牌，正给一个父亲递被子。"
    "父亲：宿舍那暖气顶不住，被子得给孩子压三层。"
    "主任：压三层还叠什么豆腐块。"
    "父亲：叠！"
    "轮到我了。表格从上到下印着：姓名、种类、年级、监护人、住址。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "林默，灰狼。高二，插班。"
    "主任的笔尖停在监护人那一栏，抬眼瞟了我一下。"
    "主任：父亲呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在外面。跑工程。"
    "主任：噢，留守。住校，A栋三〇二。被子自己带了吗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "学校发的吧。"
    "主任：发。床板挺。睡得硬，长得高。"
    "他把校牌递过来，牌子还热着，是塑封机刚压过的。正面印着校名，底下一行小字：二〇二三—二〇二四学年。"
    "我捏着校牌走出报到棚，找了个没人的地方翻过来，背面空空的，一个字也没有。"
    "我从兜里摸出圆珠笔，想在背面写点什么，落下个“林”字，看了一会儿，又拿拇指擦掉了。"
    "字留在塑封纸上擦不干净，只剩一道浅印。"
    "我把校牌塞进兜里，跟怀表搁在一块儿。两样东西在兜里碰了一下，叮的一声，很轻。"
    "中午的食堂排着长队。打菜窗口贴着手写菜单，粉笔字叫油烟熏黄了边：今日红烧肉，炖烂。"
    "排在前头的两个高年级为座位起了争执：靠窗的长桌，一边坐了人，另一边也摆着书包。"
    "左边：先来的！"
    "右边：书包先来的！"
    "眼看要动手，端着餐盘路过的周叙顿了半步。"
    voice "voice/ch1/ch1_0004_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "长桌有八张，靠窗的两张中午留给高年级，其余轮流。这是学生会九月的公告，第十四条。"
    "说完他抬手指向食堂另一头的公告栏，那边字小得看不清；起争执的两个谁也没过去看，声音倒都压下去了。"
    "周叙端着餐盘继续走，跟刚才只是顺路提了句天气似的。"
    "打菜的食堂阿姨往我盘里多压了半勺饭。"
    "阿姨：新来的都瘦。吃。"
    "我端着盘子找座位，走线很直：先绕开风扇正下方，再避开柱子背后的死角，最后停在靠窗又背墙的位置。"
    "靠窗另一头，有人把我这条路线说了出来。"
    voice "voice/ch1/ch1_0005_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你找座位的路线不错。"
    "他面前摊着笔记本电脑，屏幕的光把黑羽毛照出一层青色。颈绳上串着三枚U盘，排成一条线。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……你看了多久？"
    voice "voice/ch1/ch1_0007_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "三秒。够用。"
    "说完，他把一杯温水推到我跟前。"
    voice "voice/ch1/ch1_0008_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "压惊。食堂第一天都吵。"
    "午休的教室里，我还没决定喝不喝，旁边先伸过来一只手，把便当盒里最后一块炸鸡夹走了，爪子快得只留下一道残影。"
    $ vn3_show_cg("cg02")  # [vn3-cg] cg02
    $ persistent.vn3_cg.add("cg02")  # [vn3-cg] cg02
    voice "voice/ch1/ch1_0009_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "新来的，规矩——最后一块归跑得最快的！"
    "炸鸡进了陈朗嘴里，尾巴把课桌沿拍得直响，鼻尖蹭了一圈酱；饭盒里热气还没散，谁也没回头看他。"
    voice "voice/ch1/ch1_0010_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "鼻尖。整个都是。"
    "陈朗抹了三下，越抹越花。宋辞坐在后排，把纸巾推过去，没抬头；他的耳尖露在帽衫外面，铅笔尾在桌沿敲了两下。"
    voice "voice/ch1/ch1_0011_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "新来的，别学他抢东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我没抢。"
    voice "voice/ch1/ch1_0013_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯，所以我才说。"
    "陈朗把餐盘里的番茄拨给宋辞，宋辞又推了回去。"
    voice "voice/ch1/ch1_0014_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我吃不下。"
    "陈朗等了三秒，替他吃了，连汁都没剩。"
    $ vn3_hide_cg("cg02")  # [vn3-cg] cg02
    "宋辞的帽衫袖口露出一截黑绒，胳膊细得像两根没长开的柳条；他吃饭很慢，一小口一小口，吃到一半停下来，从兜里摸出药瓶倒了一片，就着水咽下去，药瓶是白的，标签磨得看不出字。桌上没人问，看样子这个问题以前已经问过很多次了。"
    "陈朗的手机响了，铃声是嗷嗷的狼嚎；他接起来的时候，尾巴还在摇。"
    voice "voice/ch1/ch1_0015_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "妈？我吃了吃了，食堂三块肉！……小满又咳嗽？雾化做了没？做了三回？那就再回一回！你去跟她说，哥哥周五给她带三无产品——三无辣条！"
    "他笑哈哈挂了电话，尾巴在挂断之后塌下去半秒；就半秒，等他转过头，尾巴又重新摇起来，跟刚才那通电话什么都没说过一样。"
    voice "voice/ch1/ch1_0016_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "新来的，你哪个班的？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "还不清楚。"
    voice "voice/ch1/ch1_0018_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那咱俩一块去贴名单！贴名单我最快，浆糊刷得匀！"
    "桌子正中，周叙一直没怎么开口。九月的天，他脖子上围着条洗得发白的灰围巾，陈朗凑过去，一把拽住围巾角。"
    voice "voice/ch1/ch1_0019_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大，你不热吗？"
    voice "voice/ch1/ch1_0020_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "颈椎不好，吹不得风。"
    "他脸上没变样，只把围巾往上提了提，转头看向我。"
    voice "voice/ch1/ch1_0021_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "一个人坐？过来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不用。"
    voice "voice/ch1/ch1_0023_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "菜要凉了。"
    "我看了一眼自己的盘子，饭还冒着热气；再看周叙，他已经把筷子摆正，跟自己那双摆成平行。"
    "我过去了。坐下时怀表硌着腿，我把它挪进另一边兜里。表盖磨得发亮，背面有个凸起。"
    voice "voice/ch1/ch1_0024_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "转学生。为什么来我们学校？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我爸在外面跑工程。"
    "半真半假。我爸确实在外面，只是家里只剩我一个。"
    voice "voice/ch1/ch1_0026_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那要不要住校？宿舍风大，靠窗的位子让方远挑走了。"
    voice "voice/ch1/ch1_0027_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "头也不抬，你的桌子别挨着窗。风大，灰也大。"
    "我的视线从他领口那串U盘上扫过去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你备那么多份？"
    voice "voice/ch1/ch1_0029_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据不会骗人。人会。"
    "周叙点点头，没追问。至少问得像没追问。"
    voice "voice/ch1/ch1_0030_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "下午我带你去领校牌。学生会盖完章直接去教务处，少跑一趟。"
    "他把流程说成了一句话。我点头的时候，听见自己心里那扇门开了一条缝。"
    "下午去领校牌，周叙走在前头，一路报着经过的楼。"
    voice "voice/ch1/ch1_0031_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "实验楼，下午四点锁门，钥匙在总务处，找姓崔的。食堂后门两点到四点卸货，别在那儿打闹。行政楼三层是校长室，没有事不要上去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连值班老师姓什么都知道。"
    voice "voice/ch1/ch1_0033_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "会长要管事，认人是第一课。"
    "说这话时，他顺手替后面一个人扶了门。人过去，他松手，门自己合上；连松手的时机都掐着，门不响。"
    "他语气平常，跟报一句今天多云差不多。教务处大妈盖了五个章，红蓝紫绿黑，一个章一色。"
    "大妈：少一个章都给你退回来，别嫌烦。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "麻烦。"
    voice "voice/ch1/ch1_0035_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "习惯就好。这学校的规矩，都在章上。"
    "他说这话的时候，五大章的印泥还没干透。我捏着校牌，忽然觉得那点红有点沉。"
    "回宿舍的路上经过活动室，周叙领我进去认了门。墙上挂着一幅画，黑线条拧在一起。"
    voice "voice/ch1/ch1_0036_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "丑。"
    voice "voice/ch1/ch1_0037_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "上届学长留下的，挂了七八年。"
    voice "voice/ch1/ch1_0038_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "学长留下的是画。一直不挪，是人的事。"
    "周叙笑了笑，把活动室钥匙收进抽屉。钥匙抽出时，他右手在左腕上压了一下。"
    "我上去扶了一把画框。画框比看着沉，背板厚得不对劲。旁边谁也没提这茬。"
    "窗台下方贴着社团招新登记表，一列一列排开。我扫过去，看见“周叙”的名字落在五个社团的报名单上，五个名字，五种笔迹。"
    "方远顺着我的视线看了一眼，羽毛抖了一下，没说话。"
    "宋辞收拾本子时，一页稿纸从本子里滑出来，落在地上。我捡起来递过去，纸上是密密的抄录，抬头两个字能认出来——“使用”，像一张登记表的边。"
    "宋辞接过去，扫了一眼。"
    voice "voice/ch1/ch1_0039_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "抄错了。"
    "他把那一角撕下来，折好收进兜里。剩下那页纸的撕口也是参差的，两张纸毛边能对上，我在旁边看着，没问。"
    "放学路上，我去食堂还餐盘，回来走错了两次。第二次是故意的：我把校园三条主路各走了一遍，记住哪条通围墙，哪条通后山，哪条通配电房。"
    "围墙西南角的铁丝网底下垫着一块砖。我路过时看了一眼，没停。"
    "路过保安亭，岗亭里亮着灯。驼背保安坐在里面，冲我点了下头。"
    "风里带过来一点松木皂味，我认出来了，一时想不起在哪儿闻过，也就先搁下了。"
    "保安亭窗台上摆着一只粘毛滚筒，用了一半。粘纸上粘着一层浮毛——黑的、灰的、白的，还有几根细羽。"
    "我的视线在那几根细羽上停了一下——是乌鸦的羽；我绕开岗亭，走远了。"
    "天擦黑，周叙在活动室门口拍了拍门框。"
    voice "voice/ch1/ch1_0040_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "社团招新，下周布置活动室。谁跟我干活的，今天说好。"
    "宿舍A栋三〇二，四人间，两张床空着。床板上贴着上一届学长留下的课表，纸角卷了。换毛期的浮毛在灯下飘，我从行李里摸出一只粘毛滚筒，在床板上滚了三圈。"
    "滚出来的毛团里，有狼毛、猫毛，还有几根黑的细羽。"
    "我把毛团捏在手心里看了看，摊开，撒进纸篓。"
    "熄灯前，隔壁宿舍有人冲水，声控灯应声亮了又灭。我摸出手机，给哥哥的号码打了一行字：“我到学校了。”"
    "我没发。按住那行字看了十秒，一个字一个字删掉。"
    "号码还留着，人不知道在哪。八个月前这条短信还能送到的地方，如今只剩一堆信号塔。"
    "我把手机扣在枕头边，怀表放在另一侧，不上弦，先听它走；秒针在空宿舍里一下一下响，格外清楚。"
    "——林默的记事本：9月4日。出口两个：东门、西南缺口（铁丝网下垫砖）。三条主路：教学楼—食堂—行政楼。保安亭一个，驼背保安，外八字，看表，八点差五分。围巾洗过，皂角味。松木皂味，来源不明。"
    "（“来源不明”四个字我划掉了，划得很用力。）"
    "（第二页）怀表比校钟慢两分。回家调。宋辞的稿纸，两张毛边能对上。周叙的名字在五个社团，五种笔迹。保安亭滚筒上有乌鸦细羽——这学校有乌鸦，我知道的只有一只。"
    menu:
        "去保安亭点头回礼":
            $ know_guard_outline = 1
        "凑近看抽象画":
            $ know_abstract_lines = 1
        "问围巾什么料子":
            $ know_scarf_worn = 1
    menu:
        "坐到周叙旁边去":
            $ rel_zhou += 1
            "他把菜单往我这边推了半边：“炸鸡下次让你先挑。”"
            jump ch2
        "帮陈朗把长凳摞好":
            $ rel_chen += 1
            "他冲我比了个大拇指：“新来的上道，真的。”"
            jump ch2
        "帮宋辞把散页理齐":
            $ rel_song += 1
            "他看了你两秒：“……你理得比我齐。”"
            jump ch2
        "问方远笔记本的配置":
            $ rel_fang += 1
            "他报了一串型号，末了补一句：“问这个做什么。”"
            jump ch2

label sc_ecdb9f1_CH2____:
    label ch2:  # 📍 标记点
        $ vn3_unlock_chapter("ch02")  # [vn3-progress] 章节解锁 ch02
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("suspense")  # [vn3-wire] bgm:suspense
    "转来这几天，我手机里哥哥那条没再回过的短信，我隔一会儿就翻出来看一遍。"
    "开学第二个星期，公告栏贴出了插班名单。我被分进高二（1），和陈朗同桌。"
    $ vn3_scene("bg corridor_day")  # [vn3-wire]
    "公告栏前围了半圈人。我刚抄完自己分到哪一班，纸还捏在手里。"
    $ vn3_show_cg("cg09")  # [vn3-cg] cg09
    $ persistent.vn3_cg.add("cg09")  # [vn3-cg] cg09
    "陈朗从旁边凑过来，肩膀挨着肩膀。"
    "他伸手把纸往自己那边带了带，指着表格上自己那一栏，嘴已经先张开了。"
    "他的第一句话是："
    voice "voice/ch2/ch2_0042_chenlang.ogg"  # [vn3-wire]
    chenlang "跟你坐一块儿好。你块头稳，靠着你睡午觉不晃。"
    $ vn3_hide_cg("cg09")  # [vn3-cg] cg09
    $ vn3_scene("bg classroom_day")  # [vn3-wire]
    $ vn3_focus("linmo")  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    vn3_linmo "我不认识你。"
    voice "voice/ch2/ch2_0044_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "一个星期就认识了！真的，一个星期！"
    "他真的只用了一个星期。星期三，我的运动饮料忘在操场，是他给拎回来的。星期四，数学作业他抄我的，抄完连“解”字都描了红。星期五，他把半包肉干摆在两人课桌中间，谁吃都行。"
    "肉干是小满牌的。包装袋上印着一头咧嘴笑的小狗，牵着气球。"
    voice "voice/ch2/ch2_0045_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妹的零食厂出的。不是，是我妹她爸开的，就是我爸。我妹负责试吃。试吃工资一天一块五。"
    "他说这些的时候一直在笑。他的座位抽屉里有一个铁皮铅笔盒，盒子里除了笔，还有一张对折的纸。对折的纸他每天要看一遍，看完塞回去，塞的动作很轻。"
    "我后来才知道，那是缴费单。这是后话。星期四放学，陈朗拖我跑遍全校，认的是门。"
    voice "voice/ch2/ch2_0046_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "操场，器械室在西北角，钉子管够。食堂后门，两点半卸货，师傅人好，帮着抬一箱能蹭瓶汽水。器材室，大爷姓崔——不是，总务处姓崔，器材室大爷不姓崔，姓什么来着——反正你喊大爷就行！"
    "器材室的大爷正坐在门口择豆角，看见他们，头都没抬。"
    "大爷：跑什么跑，地刚拖。"
    voice "voice/ch2/ch2_0047_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "大爷，他新来的，记个脸！"
    "大爷：脸都一个样，记手。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……记手？"
    "大爷：手不会说谎。体育生手上有茧在指根，读书娃茧在中指。你们俩，一个指根，一个中指。齐了。"
    "他说完继续择豆角。我出了门才反应过来——大爷已经把他归了类。"
    "陈朗在旁边竖着大拇指，一脸服气。"
    voice "voice/ch2/ch2_0049_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "大爷眼毒！全校的钥匙他闭着眼摸得出来！真的，闭着眼！"
    "第一个星期五放学后，五个人在活动室碰头。说是碰头，其实是周叙把人叫齐的。通知发在群里，短短一行：“今晚活动室。带笔。”"
    "方远到得最早，周叙第二个，宋辞踩着放学铃，陈朗是从操场跑来的，我最后进门。"
    "我记下了这个顺序。谁怕迟到，谁不在乎——他不问，只记。"
    "方远把一张打印纸拍在桌上。缺勤记录，一栏一栏，到三周前齐齐断掉。"
    voice "voice/ch2/ch2_0050_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "许闻。高二（3），数学竞赛，拿奖学金的。三周前起，所有记录停了。"
    voice "voice/ch2/ch2_0051_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "停了是什么意思？"
    voice "voice/ch2/ch2_0052_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "课停了，饭卡停了，宿舍床位退了。人没了。"
    "宋辞的铅笔尾在桌沿敲了三下，停住。"
    voice "voice/ch2/ch2_0053_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "报警了吗？"
    voice "voice/ch2/ch2_0054_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "家长报过。备案编号我也查了——查无此件。"
    "活动室里只剩风扇的声音。风扇的摇头刮过每个人的头顶，一片，又一片。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "编号哪来的？"
    voice "voice/ch2/ch2_0056_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "许母给我看的回执。她什么都留着。"
    "方远说到这里顿了顿，才接着往下讲。"
    voice "voice/ch2/ch2_0057_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "回执我复印了一份。编号007。她的东西，从今天起也有一份在我这儿。"
    voice "voice/ch2/ch2_0058_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "周叙。叙旧的叙。别给我加“小”字。"
    voice "voice/ch2/ch2_0059_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "门禁和学籍档案在学生会。我明天去调。"
    "他转着笔说这句话。笔在指间转得很匀。"
    voice "voice/ch2/ch2_0060_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "老大转笔真溜。"
    voice "voice/ch2/ch2_0061_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "紧张就转。"
    "他笑了。陈朗也笑，笑着笑着举起手。"
    voice "voice/ch2/ch2_0062_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那校长那边呢？我去盯。"
    voice "voice/ch2/ch2_0063_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你盯你的训练。"
    "陈朗还是去了。临走他把任务又问了一遍——去哪儿、看什么、几点回。周叙一条条答，答得像排班。问完之后，陈朗自己又补了一句。"
    voice "voice/ch2/ch2_0064_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我看人不行，看腿行。谁的腿在哪个点迈哪一步，我一眼一个准。真的！"
    "宋辞在本子上添了一行字，添完念给大家听。"
    voice "voice/ch2/ch2_0065_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "九月八日，立案。许闻，十七岁，断档三周。我的小说写到第几章了？——第七章。"
    "他把“第七章”三个字圈了起来。圈了两道。"
    voice "voice/ch2/ch2_0066_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "第七章是分水岭。前面全是铺垫。"
    voice "voice/ch2/ch2_0067_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "铺垫是什么意思？"
    voice "voice/ch2/ch2_0068_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "意思是，主角还没遇到事。遇到了，就是第八章。"
    "他把本子合上，合得很轻，像怕惊着哪一页。"
    voice "voice/ch2/ch2_0069_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "什么小说？"
    voice "voice/ch2/ch2_0070_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "没有的小说。"
    "他说完就把本子合上了。没人看得懂。方远的羽毛抖了一下。"
    "第二天是周六，周叙照常调档案。我没跟去，他去了趟机房外——方远在里面待了一整天，出来的时候眼睛是红的。"
    "方远把一张打印纸递给我，上面是许闻的社团登记照，笑得拘谨，牙露了一半；他没哭，眼睛红是盯屏幕盯出来的。"
    voice "voice/ch2/ch2_0071_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "认一下。他跟我一样大。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你们很熟？"
    voice "voice/ch2/ch2_0073_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "初中同桌。"
    "他没再说。他把照片拿回去，夹进一个透明文件袋，文件袋上贴着标签：001。"
    "周日晚上，我在宿舍楼道里碰见周叙抱着一摞档案袋。袋子上的编号很整齐，一个不缺。"
    voice "voice/ch2/ch2_0074_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "档案室周日晚没人，调东西不打扰人。你要看哪一份，我拿给你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "门禁的。"
    "周叙把最上面那份抽出来递给我，没有犹豫，也没有多余的话。"
    "我翻了两页。格式很旧——姓名、事由、时间。我见过这种格式。"
    "在哪儿见过，我想了一下，没想起来。其实就是还没见过的那个密室。这是后来才对上的事。"
    "周一傍晚，陈朗从体育组回来，一进门就摸鼻子。"
    voice "voice/ch2/ch2_0076_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "校长去了旧校舍。没别的，真的，没别的。"
    "他打了个大喷嚏。宋辞起身把窗户关上一半。"
    "陈朗喘匀了气，忽然从兜里摸出一支笔，学着周叙的样子转。笔在他爪里滚了两圈，掉在地上。"
    "他捡起来，又转，又掉。第三圈终于转住了。"
    voice "voice/ch2/ch2_0077_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "看见没！老大转我也转！真的！"
    "没人告诉他，那支笔转得比平时快。方远的目光从陈朗的鞋上扫过，又落到我脸上，抬了抬下巴。"
    "陈朗的鞋帮上沾着几粒红砖屑。旧校舍的红砖。"
    "方远没说，我也没说，两个人都把这粒红砖屑咽进了肚子里。"
    "周三下午，我跟着周叙去档案室。周叙进门先跟管理员打招呼，报班级，报事由，登记表填得一行不落。"
    "印泥、签收、归还原位，每一步都做在管理员眼皮底下。"
    "管理员是个上了年纪的鹿，角上挂着老花镜，推一下，滑一下，再推一下。"
    "管理员：会长办事，放心。"
    "铁柜按年份编号，柜门上有索引卡。我的视线在三月份那格停了一下——门禁记录归档到三月的，只有薄薄一册。"
    "出了档案室，我走出去几步，又回头朝里面看了一眼。"
    voice "voice/ch2/ch2_0078_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "怎么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没什么。你很熟练。"
    voice "voice/ch2/ch2_0080_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "学生会的事，做熟了。校长也常夸我办事让他省心。"
    "他把笔转了一下，就一下。走廊里贴着招新的海报。有一张是文学社的，招新语只有四个字：写字的人。落款宋辞。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你招新语就写四个字？"
    voice "voice/ch2/ch2_0082_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "多一个字都多余。会写字的人，看见就懂。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我看见了，没懂。"
    voice "voice/ch2/ch2_0084_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那你不是会写字的人。你是会看的人。也不赖。"
    "校门口的路灯下站着个人。我出门的时候就看见她了，等到两人从档案室绕回来，她还站在那儿。"
    "许闻的母亲，抱着一块写名字的板子。板子上是马克笔写的字：许闻。12月21日生日。妈妈等你吃饭。"
    "板子的边角包着一圈透明胶——胶是新的，边角是旧的。她每天来第一件事，是换一块抹布擦板子。擦完，把抹布叠成方块，塞回布袋。"
    "那块抹布洗得发白。三周，二十一天，一天一个方块。"
    "她往每个进校门的人手里塞寻人传单。有兽人接了，低头看两眼，走出十步就揉进兜里。有兽人不接，绕着走。"
    "有辆出租车在她面前停下又开走——司机放下车窗问了一句，她摇头，司机又开走了。这样的车，我后来数了数，一小时来四辆。"
    "我伸手接了一张寻人传单。"
    "传单的边角被雨浸过，纸面发皱——印发的日期，是三周前。三周来，印数没变，纸也没换过新的。板子上的字，马克笔描过一遍又一遍，描到笔画堆起来。"
    "传单背面有一行铅笔字，很淡：妈，我去去就回。"
    "是许闻的笔迹。跑出去之前留在桌上的，被她翻出来印了上去。"
    "我捏着传单站了一会儿。传单上的字他一个都没念出来。"
    "她站到路灯全亮，才收板子回家。方远站在窗边看了很久，羽毛一根根塌下去。"
    voice "voice/ch2/ch2_0085_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我看她三个星期了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你认识她？"
    voice "voice/ch2/ch2_0087_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……不认识。"
    "他没看我。颈绳上的U盘硌出一道印子。"
    "晚自习后，我把那张传单夹进记事本。夹之前，我把传单上的字抄了一遍，抄在记事本里。传单纸脆，怕碎。"
    "背面那行铅笔字，我没有抄下来。抄到“妈妈等你吃饭”那一行，我停了笔。"
    "我把传单折好压平——我要自己把哥哥的事查清楚，不能再只等别人把线索递过来。"
    "哥哥的短信也是这样的——“降温，加衣”。四个字，一个道理：人不在，话在。我把笔帽扣上，扣得很慢。"
    menu:
        "跟周叙去档案室":
            $ know_xuwen_file = 1
            jump ch3
        "跟陈朗再盯一次校长路线":
            $ know_chen_access = 1
            jump ch3
        "陪宋辞排三周的时间线":
            $ item_timeline = 1
            jump ch3
        "帮方远看监控截图":
            $ know_fang_usb = 1
            jump ch3

label sc_17804b56_CH3______:
    label ch3:  # 📍 标记点
        $ vn3_unlock_chapter("ch03")  # [vn3-progress] 章节解锁 ch03
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("suspense")  # [vn3-wire] bgm:suspense
    "周一的图书馆人不多，自习区的长桌上立着一块“保留”三角牌，牌下压着一本字典。管理员说那位置是留给一个猫学生的，他三年来每天固定坐那儿，雷打不动。"
    "我走过去的时候，宋辞正把一页稿纸推过来，帽衫压得很低，只露出半截白耳。稿纸上一行铅笔字：三天后，体育馆，有人晕倒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你写的？"
    voice "voice/ch3/ch3_0089_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "瞎写的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么写这个？"
    voice "voice/ch3/ch3_0091_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "手熟。"
    "宋辞把稿纸抽回去的工夫，我瞥见纸角有一小段抄录，抬头两个字还能认出来——“使用”，像一张登记表的边。没等看清，纸已经折起来了。"
    voice "voice/ch3/ch3_0092_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这页拿去。烧掉也行，垫桌角也行。"
    "我把稿纸收进记事本，没有烧。他早留意过宋辞稿纸的折角系统：左上角折角的是待查的事，右上角折角的是查完的，没有折角的是写着玩的；预言那页折在左上角，折得很小，不凑近看不见。"
    "我问他为什么用折角，不用标签。"
    voice "voice/ch3/ch3_0093_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "标签会被撕。折角长在纸上，撕角就毁证据——毁证据的人会犹豫。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你在防谁？"
    voice "voice/ch3/ch3_0095_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我不防谁。我让纸帮我防。"
    "宋辞把本子摊开给我看了三十秒，时间由他自己数着，到点就收。三十秒里我只记下三页折了左上角、两页折了右上，至于哪三页，无从得知。这正是折角的本意：让看的人知道有账，不让看的人知道账上写着什么。"
    "回教室的路上，陈朗凑过来。"
    voice "voice/ch3/ch3_0096_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他给你看什么了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "一页废稿。"
    voice "voice/ch3/ch3_0098_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "宋辞的废稿可金贵了！我讨了半年，就讨着一张——上面写的是“番茄要挑软的，软的沙瓤”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这也是小说？"
    voice "voice/ch3/ch3_0100_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这是菜谱！他给我妈抄的！哦不对，是给我抄的，我妈不上他的当。"
    "他笑得直拍大腿，笑完又压低声音补了一句。"
    voice "voice/ch3/ch3_0101_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他给我妈抄菜谱，我妈真照着做了。番茄炒蛋，确实甜。"
    "三天后早自习，体育馆晨训。哨声停在第三圈，一个体育生直挺挺倒了下去，跑鞋滑出去半米。校医抬人的时候，秒表还挂在计老师脖子上晃；校医推着空轮椅回来，轮子上粘着跑道胶粒，宋辞在旁边看了一眼，低头在本子上添了一行。"
    "被扶起来的体育生开口第一句话是：昨晚加练到十一点。"
    "混乱里宋辞没站在原地，他绕到记录台旁边，登记本就摊在那儿。他扶了一下自己的胃，借着弯腰的姿势看了两行，直起身就走，前后一共四秒，我在三步之外全看见了。"
    "回教室的路上，我问他看见什么了。"
    voice "voice/ch3/ch3_0102_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两行字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪两行？"
    voice "voice/ch3/ch3_0104_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "周三，18:00—21:00，高二（2），加训，批准人空着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "批准人空着？"
    voice "voice/ch3/ch3_0106_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "空着的意思是，加了训，没人担责。人倒了，就是“个人行为”。"
    "我把这句也记进了右栏，发现右栏最近长得很快。计老师皱着眉翻开手里的记录本要查，宋辞站在窗边，视线落在那本记录上，停了两秒，才挪开。那行字他写得很慢，我后来背了很多遍。"
    $ vn3_focus("linmo")  # [vn3-cg] cg03 期间不登台、不出名牌
    $ vn3_show_cg("cg03")  # [vn3-cg] cg03
    $ persistent.vn3_cg.add("cg03")  # [vn3-cg] cg03
    "窗边那块光正好落在他的本子上。铅笔尖压着横线，一个字一个字往里填。"
    "右栏已经写到了纸的下半页。他写的时候肩膀不动，只有手腕在走。"
    "本子的折角都在左上。后来我才想明白，那是他给自己留的记号——真有人翻，翻到的是他想让翻到的那几页。"
    "写完他把笔搁回页边，指节压出一道折痕，才合上本子。"
    $ vn3_hide_cg("cg03")  # [vn3-cg] cg03
    "第二节课后，我在医务室外的走廊里听见教导主任的声音，隔着半掩的门传出来。"
    "教导主任：晨训加练，谁批的？登记表呢？没登记就是没批——出了事谁担？"
    "计老师：临时加的。孩子想冲赛。"
    "教导主任：想冲赛就能不加登记？把孩子给我领过来，我要问问。"
    "门开了，体育生低着头出来，跟着教导主任走了。宋辞靠在走廊另一头，把这一幕收进本子的右栏，随即吞了一片药——白色药瓶，标签磨得看不出字，吞完他又按了按胃。"
    "陈朗挤到栏杆边看了一眼。"
    voice "voice/ch3/ch3_0107_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "二班的，跟我一个训练量。他的表比我准。"
    voice "voice/ch3/ch3_0108_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "词儿全应了！一个字不差！"
    voice "voice/ch3/ch3_0109_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "巧合。"
    "当天下午陈朗真去找了宋辞，站在文学社门口喊。"
    voice "voice/ch3/ch3_0110_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "辞哥！再给我一条！预测我下回考试！"
    voice "voice/ch3/ch3_0111_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "预言不能求。"
    voice "voice/ch3/ch3_0112_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为啥？"
    voice "voice/ch3/ch3_0113_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "求来的都不准。准的是看出来的。你要是信预言，你就不会自己看了。"
    voice "voice/ch3/ch3_0114_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我信你总行了吧！"
    voice "voice/ch3/ch3_0115_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "信我，就是不看。"
    "陈朗站在原地绕着脑袋想了半天，只通了一半。"
    voice "voice/ch3/ch3_0116_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……那我半信！一半看你，一半自己看！"
    voice "voice/ch3/ch3_0117_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "行。半信，比全信强。"
    voice "voice/ch3/ch3_0118_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哪有那么巧的巧合！"
    voice "voice/ch3/ch3_0119_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那我下次写你数学及格。"
    "陈朗噎住了，全班就他的数学从没及格过。"
    "中午的食堂，周叙的餐盘换了样：番茄牛腩，昨天是溜肉段，前天是地三鲜。"
    voice "voice/ch3/ch3_0120_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大你这是点菜还是翻牌子？"
    voice "voice/ch3/ch3_0121_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "食堂阿姨手艺好，我都想试试。"
    "他把牛腩吃得干干净净，连汤都没剩，三个菜的盘子光得像洗过。方远在旁边看着，羽毛抖了一下。"
    voice "voice/ch3/ch3_0122_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "老大从不剩菜。"
    voice "voice/ch3/ch3_0123_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "浪费粮食，会长要检讨的。"
    "周叙拿一句真话挡回了话头，我的视线在那串菜名上停了停，又挪开——他先按下没追问，只当是普通的菜。打菜的阿姨从窗口探出头。"
    "阿姨：会长，牛腩合口不？你妈以前也爱吃我这一口，就是她不吃香菜——跟你一个毛病。"
    "周叙的筷子停了半秒。"
    voice "voice/ch3/ch3_0124_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……合口。谢谢阿姨。"
    "他把这半秒收得很平，邻桌没人注意，我却注意到了：阿姨说“你妈以前也爱吃”，听着像认识他妈，可阿姨在食堂干了几年，周叙的妈妈六年前的秋天就不在了。阿姨转身给下一份打菜，顺口又补了一句。"
    "阿姨：会长你要添饭自己添，别老让陈朗替你跑——他跑三趟腿，我看着都累。"
    voice "voice/ch3/ch3_0125_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "习惯了。有人跑，说明有人管我。"
    "他说得轻描淡写，陈朗在旁边听得直点头，像被表扬的是自己。我把这一段夹进记事本，没写名字，只记了一句：食堂阿姨认识他妈。"
    "周叙把没动的那碟素菜推给陈朗。"
    voice "voice/ch3/ch3_0126_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "长身体。"
    voice "voice/ch3/ch3_0127_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大你自己不长吗？"
    voice "voice/ch3/ch3_0128_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我不长了。定型了。"
    "推出去的菜端回来时见了底，陈朗连盘子都擦干净了；他自己那只盘子，依旧光得像洗过。"
    "下午两节连堂的语文课上，我在座位上把预言那页稿纸翻出来又看了一遍：“三天后，体育馆，有人晕倒。”字是铅笔写的，起笔轻、收笔重，写的人手腕上压着一层旧茧——那是常年按胃按出来的，握笔反倒磨不出这种茧。我把稿纸放回去，心里记下：写这种字的人，嘴上说的是“瞎写的”。"
    "放学路过医务室，宋辞在门口停了一步，没进去。"
    voice "voice/ch3/ch3_0129_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我的胃，习惯了。"
    "走廊拐角，他靠着墙吞了第二片药，我把手里的水递过去，宋辞接过来喝了一口，又还回来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "一天几片？"
    voice "voice/ch3/ch3_0131_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "按疼算。不按天。"
    "他顿了顿，接着说。"
    voice "voice/ch3/ch3_0132_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别学我囤药。学我记账——疼了几次，几点疼，吃了什么。纸上留了，医生才有的看。"
    "他说的“记账”，当天晚上就给我上了一课。活动室里，他把两本本子并排摊开，一本是我的记事本，一本是他自己的。"
    voice "voice/ch3/ch3_0133_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你记的是事。我记的是事缝里的事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "缝？"
    voice "voice/ch3/ch3_0135_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你写“周三，教导主任查晨训登记”。我写“周三，教导主任查晨训登记，查到第二页就停了——第二页是十月”。也就是说，他只在意上周的登记，不在意这个月谁没登记。"
    "我看着自己那一行，又看他的，同样一件事，他拆出了方向。"
    voice "voice/ch3/ch3_0136_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "记账三栏。左，日期。中，发生了什么。右，你没看懂的地方。右栏越大，你离事情越近。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "右栏大不是坏事吗？"
    voice "voice/ch3/ch3_0138_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "右栏空着才坏。右栏空着的人，以为自己什么都懂了。"
    "他翻到自己的右栏给我看，最近记了三条——"
    "“周一，食堂。周叙素菜推陈朗，荤菜全光。为什么是素菜。”"
    "“周三，体育馆。教导主任查登记只查一页。为什么只查一页。”"
    "“周五，活动室。会长抽屉里的钥匙，比周一多了一把。哪来的。”"
    "最后一条我没见过，钥匙的事，宋辞记在了他前面。"
    voice "voice/ch3/ch3_0139_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你的本子借我看看。"
    "我递过去，他翻了两页就还回来。"
    voice "voice/ch3/ch3_0140_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "字很好。右栏空了三天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……那三天我看懂了。"
    voice "voice/ch3/ch3_0142_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那你三天没看懂任何东西。"
    "他说完就走，耳朵在帽衫里贴得平平的。护士从门里探出头，冲他招手。"
    "护士：又来了？这个月第四回。"
    voice "voice/ch3/ch3_0143_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "记账来的。"
    "护士：你这孩子，病没病，先学会挂号了。"
    "我跟在后面，把这句话记下了：这个月，第四回。"
    "晚自习后，宋辞在走廊里被两个低年级的拦住，两人捧着一本杂志。"
    "低年级：辞哥！我们投稿被毙了！编辑说“太满”！什么叫太满？"
    voice "voice/ch3/ch3_0144_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "太满就是，你把十句话写成了一句话的力气。"
    "低年级：那怎么办？"
    voice "voice/ch3/ch3_0145_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "删。删到你自己心慌，就对了。"
    "他把杂志还回去，走了两步，又回过头。"
    voice "voice/ch3/ch3_0146_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "还有。毙稿不毙人。别信反的。"
    menu:
        "追问宋辞的药瓶":
            $ know_song_pills = 1
            jump ch4
        "把预言和日期记下来":
            $ item_prediction_note = 1
            jump ch4
        "连记一周的菜单":
            $ know_menu_watch = 1
            jump ch4
        "替宋辞挡掉议论":
            $ flag_song_shielded = 1
            jump ch4

label sc_2a2a70aa_CH4______:
    label ch4:  # 📍 标记点
        $ vn3_unlock_chapter("ch04")  # [vn3-progress] 章节解锁 ch04
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg old_school_ext_night", [bg_pan_h])  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    "夜探是陈朗提议的，方远补充的，周叙批准的——三道手续，一天走完。周五下午最后一节课，方远在活动室把准备摊开：一张手绘路线图，一份时间表，五个信封。"
    voice "voice/ch4/ch4_0147_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "路线图人手一份，看完收回。时间表——晚十点进，十一点半前必须出来。超时我没法救你们。"
    voice "voice/ch4/ch4_0148_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "超时会怎么样？"
    voice "voice/ch4/ch4_0149_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不知道。我规划里没有超时。"
    voice "voice/ch4/ch4_0150_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他的规划里也没有意外。所以他怕意外。"
    voice "voice/ch4/ch4_0151_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……我不怕意外。我防意外。"
    voice "voice/ch4/ch4_0152_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "防就是怕的礼貌说法。"
    "方远没接话，把五个信封挨个发下去，里面是路线图；发到我那份时，他多停了半秒。"
    voice "voice/ch4/ch4_0153_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你那份，多画了一个东西。出去之后再看。"
    "铁丝网的缺口是方远找的，他找了三个晚上：第一晚绕错了围墙，第二晚踩进排水沟，第三晚在西南角停住，蹲下去扒开一丛野蔷薇。缺口就在蔷薇后面，宽度刚够一个人侧身，铁丝网的断口用胶布缠过，一圈压一圈，缠得很仔细，不扎手。"
    voice "voice/ch4/ch4_0154_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "有人比我们先发现这里。缠胶布的人怕伤着后来的人。"
    voice "voice/ch4/ch4_0155_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那人是好人？"
    voice "voice/ch4/ch4_0156_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不知道。但他剪铁丝网用的是斜口钳，断口很齐。搞技术的，或者，当过兵的。"
    "出发前他在活动室把活儿分了：谁放哨，谁开锁，谁记路，谁殿后。陈朗把手举得最高。"
    voice "voice/ch4/ch4_0157_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "殿后我来。我跑得快，跑得最快！"
    voice "voice/ch4/ch4_0158_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "殿后不是跑得快的人干的。殿后是跑得慢也不慌的人干的。"
    "陈朗想了三秒，还是不肯让。"
    voice "voice/ch4/ch4_0159_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我还是殿后。我不慌！我从不慌！"
    "方远给人手发了一枚哨子，塑料的，一毛钱一个那种。其实批下夜探的是周叙：周五下午他把一张纸贴在活动室墙上，《校外集体活动安全须知》，学生会的公文格式，末尾一行写着参加人签字、责任自负、组织人担首尾。"
    voice "voice/ch4/ch4_0160_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "万一被抓呢？"
    voice "voice/ch4/ch4_0161_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "被抓的说不知道谁组织的。首尾我担。"
    "他说“担”的时候没抬眼，签完自己那份就走了。那份须知后来还贴在墙上，没人揭；揭了，就等于承认这五个签名里有一个是真的。"
    "出发前一晚，方远在群里发了三条规矩。“一、22:00集合，22:30进，23:30前必须出来。”"
    "“二、失联超过十分钟，其他人在缺口集合，不许回去找。”"
    "“三、看什么记什么，回来写下来，不许用嘴对答案。”"
    "陈朗对第二条规矩提出了抗议。"
    voice "voice/ch4/ch4_0162_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不回去找？那人不就丢了？"
    voice "voice/ch4/ch4_0163_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "回去找的人，也会变成丢的人。"
    voice "voice/ch4/ch4_0164_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……你这话好冷。"
    voice "voice/ch4/ch4_0165_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "冷的话省事。热的话费命。"
    "宋辞把三条规矩抄进本子，抄完补了一句：我加一条——谁胃疼谁出列，不许装。"
    voice "voice/ch4/ch4_0166_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "同意。"
    voice "voice/ch4/ch4_0167_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "同意。交给我盯。"
    "他把自己排在了“盯人”的位置上，盯人的人不用看别的。"
    voice "voice/ch4/ch4_0168_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "走散了吹三短一长。别喊名字。名字会顺着风走。"
    "周叙把哨子收进围巾里，宋辞把哨子拴在铅笔尾上，我把哨子放进怀表旁边那个兜。"
    "旧校舍黑着，门廊的告示牌掉了一半漆：建于1997。走廊里一股稻草和霉混在一起的味道，地上留着深深浅浅的脚印，有人的，有爪的，最上面一层是新的——今晚之前就有的。走廊尽头有一扇铁门，挂锁是旧的。"
    voice "voice/ch4/ch4_0169_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我来拧。"
    "锁开了，门轴发出一声长音，像老牛叹气。门后一间密室，灯绳一拉，白光罩下来：墙上挂着一幅撕掉角的狼头画像，手电只照亮一只眼睛，另一只沉在暗里。钉子还留在墙上，我数了数，十九颗。画像的嘴角往上挑着，像在笑；手电扫过去，画像的眼睛不反光。"
    $ vn3_focus("linmo")  # [vn3-cg] cg04 期间不登台、不出名牌
    $ vn3_show_cg("cg04")  # [vn3-cg] cg04
    $ persistent.vn3_cg.add("cg04")  # [vn3-cg] cg04
    "手电光柱停在画像那只金瞳上，墙皮碎屑顺着光柱往下掉。"
    "我把光挪开半寸，那只眼睛像又跟回来——画的人把瞳仁的角度掐得刚好，站在哪儿都躲不开。"
    "屋子当中一张桌子，桌上一本翻开的登记簿，最后一条记录的位置，纸被撕走了一半，撕口齐整；桌角还有一卷胶带，纸芯上写着“96”。桌腿边放着一双拖鞋，鞋口朝里——主人脱鞋进屋，坐了一会儿，光脚走的。墙角还立着一张折叠行军床，床架上有压痕，褥子叠得方正，是军队的叠法。方远拍了照，没有碰屋里任何东西。"
    $ vn3_hide_cg("cg04")  # [vn3-cg] cg04
    voice "voice/ch4/ch4_0170_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "有人在这儿过夜。不止一次。"
    "方远戴上手套，翻登记簿的前几页。字是钢笔的，格式很旧——姓名、事由、时间；翻到中间，字迹换了，格式没换。"
    voice "voice/ch4/ch4_0171_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "两个记簿的人。前面这个，字往右倒。后面这个，字往左倒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "格式跟档案室的一样。"
    voice "voice/ch4/ch4_0173_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一样。本校制式，至少用了三十年。"
    "宋辞在门口站着没进，耳朵贴着头，声音很低。"
    voice "voice/ch4/ch4_0174_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这里的灰，是被人扫过的。"
    voice "voice/ch4/ch4_0175_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "谁闲得没事扫密室啊——"
    "话没说完，警报响了。那声音不像学校用的，是铁皮喇叭的哑嗓，劈着响。手电光从走廊两头扎过来，陈朗跑在最后，在门槛上绊了一下，整个人摔在门框上，手先撑了地，正好把追过来的人挡了一下。"
    "铁门门轴上拉着一根细铁丝，连着红外感应——他们推门的瞬间信号就接到了值班室，喇叭只是晚响了几秒。"
    voice "voice/ch4/ch4_0176_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "跑！"
    voice "voice/ch4/ch4_0177_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "在前面压着嗓子：左拐，缺口！"
    "他喊得没回头，第三道弯、第五道弯、缺口的位置，他像背过一样报出来。我被周叙拽出缺口，铁丝网在身后哗啦作响，胶布缠的断口刮过我的手背，没扎破——缠胶布的人没骗人。"
    voice "voice/ch4/ch4_0178_ziyu.ogg"  # [vn3-wire]
    ziyu "我提前踩过点。三道弯我记了两遍，错不了。"
    "跑出两条街，陈朗才追上来，右手抖得握不住手电。追上来之前，他在走廊里殿后殿住了：跑出铁门前他回头数了一眼手电，三支，他冲我喊了一句“少两支，是辞哥和方远的”；人在逃命，数没停。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "手怎么了？"
    voice "voice/ch4/ch4_0179_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "吓的！就是吓的！"
    "他右手在抖，左手稳稳扶着墙，笑得很大声，笑完打了个哆嗦。周叙把水递给他，回头看了眼旧校舍的方向。"
    voice "voice/ch4/ch4_0180_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "今晚的事，出了这个圈子谁都不许说。"
    voice "voice/ch4/ch4_0181_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "照片呢？"
    voice "voice/ch4/ch4_0182_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "照片不能碰。"
    "没有人问他为什么知道“不能碰”。陈朗喘匀了气，问出了那个问题。"
    voice "voice/ch4/ch4_0183_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那些照片……是谁的？"
    voice "voice/ch4/ch4_0184_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不知道的东西，别碰。"
    "宋辞的铅笔尾在栏杆上敲了一下，开口带了刺。"
    voice "voice/ch4/ch4_0185_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他答得比警报还快。"
    "我想问，怀表在兜里硌了我一下，我把话咽了回去。五个人蹲在街角缓气，街角的录像厅在放老片子，音箱震得地皮麻，陈朗先开口。"
    voice "voice/ch4/ch4_0186_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "暗号想好了没？以后进旧校舍，对“今晚的月亮”。"
    voice "voice/ch4/ch4_0187_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "圆的。"
    voice "voice/ch4/ch4_0188_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……幼稚。"
    "方远嘴上说幼稚，手已经先把手机音量按到了静音——暗号他也想听。"
    voice "voice/ch4/ch4_0189_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "数人头！我数的——一、二、三……我、林默、老大、辞哥、方远！五个！五个！"
    "他数到第三个时数串了一遍，又从头数，数完还把每个人的脸挨个指了一遍。"
    voice "voice/ch4/ch4_0190_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "下周还来不？"
    voice "voice/ch4/ch4_0191_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "先看看情况。"
    "他按住了，按得不动声色。从街角散伙前，宋辞提议开一个三分钟的复盘会，规矩：每人一句，说看见了什么，不许重复。"
    voice "voice/ch4/ch4_0192_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "灰是新扫的，扫帚是棕毛的，墙角有扫痕。"
    voice "voice/ch4/ch4_0193_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "登记簿两种笔迹，格式三十年没变。桌上一双拖鞋，鞋口朝里——有人当这儿是家。"
    voice "voice/ch4/ch4_0194_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "门轴下沿有新油，锁是好开的。我拧了三下就开了——平时要五下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "钉子十九颗。撕口齐整，撕的人不着急。"
    "轮到周叙，他把手里的水瓶盖拧上，拧得很紧。"
    voice "voice/ch4/ch4_0196_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我看到了你们，都回来了。"
    "没人接话，风把录像厅的音箱声送过来一截，又送走了。宋辞在本子上记了这行，记完自己看了一遍。"
    voice "voice/ch4/ch4_0197_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……这算什么答案。"
    voice "voice/ch4/ch4_0198_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "算我看到的。"
    "回去的路上，方远和我落在最后。"
    voice "voice/ch4/ch4_0199_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "登记簿上两种笔迹。前面那个往右倒的，我见过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在哪儿？"
    voice "voice/ch4/ch4_0201_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "学生会的值班簿。周叙的字，往右倒。"
    "我的脚步没停，心里记了一笔。往左倒的那个呢——他没问；问了，方远就得回答“还在查”。让数据自己说话，是方远的规矩。"
    "分开前，方远把信封收走，挨个检查，五张路线图一张不少。"
    voice "voice/ch4/ch4_0202_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你那份，看了没有？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "还没，回去路上再看。"
    voice "voice/ch4/ch4_0204_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "回去看。多画的那个东西，是警告。"
    "我回宿舍展开，路线图的边上，方远用铅笔补了一小行字：“西南缺口不要告诉任何人。包括他。”"
    "“他”字底下没有名字。我盯着那个字看了很久，把路线图折好，压在记事本最底下。熄灯前我又展开了一次，对着走廊透进来的光看：铅笔字的压痕比字迹本身深，写的人用力很大，纸的背面能摸出棱。用力写一个“他”字，纸背压出两道痕。那只眼睛我越想越熟，熟得我不想往下想。"
    "——林默的记事本：9月22日。铁门，挂锁，画像只剩一只眼睛，钉子十九颗。登记簿两种笔迹：右倒（周叙），左倒（待查）。桌角胶带纸芯“96”。桌下一双拖鞋，鞋口朝里。陈朗右手抖，左手稳，摔倒时手先撑地。警报两分钟就来——太快了。周叙背得出三道弯。缺口断口的胶布——缠胶布的人怕伤后来者。方远路线图上的铅笔字：西南缺口不要告诉任何人，包括他。"
    menu:
        "扶陈朗殿后":
            $ know_chen_hand = 1
        "冲回去拍那只眼":
            $ item_photo_eye_pic = 1
        "护宋辞先撤":
            $ know_song_breath = 1
        "跟方远记下地下入口":
            $ know_old_route = 1
    menu:
        "替陈朗把夜探瞒过去":
            $ rel_chen += 1
            "他第二天塞来半包肉干：“封口费升级版，真的。”"
            jump ch5
        "把手电让给周叙":
            $ rel_zhou += 1
            "他接过去，替我挡了一段风。"
            jump ch5
        "给宋辞灌了半壶热水":
            $ rel_song += 1
            "他捧着杯子没说话，耳朵从帽衫里支起来一点。"
            jump ch5
        "帮方远背电脑包":
            $ rel_fang += 1
            "他把包递过来，说了句：“别摔。”"
            jump ch5

label sc_39a38f9c_CH5________:
    label ch5:  # 📍 标记点
        $ vn3_unlock_chapter("ch05")  # [vn3-progress] 章节解锁 ch05
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg activity_day")  # [vn3-wire]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    $ know_keyhole = 1
    "迎新晚会是周叙上任学生会后的第一件大事。彩排在周三，两个节目的道具撞了车——合唱队和说唱社都要用那面大鼓。说唱社的社长嗓门大，进门就拍桌子。"
    "说唱社长：鼓是我先报的！单子上写着！"
    "合唱队长不吭声，把报名单的复印件放在桌上，单子上的日期早三天。"
    "说唱社长：你们提前填的！"
    "合唱队长：单子不会撒谎。"
    "眼看要吵起来，周叙进来了。他没劝，先给两边各倒了一杯水，然后翻开自己的登记簿。"
    voice "voice/ch5/ch5_0205_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "鼓归合唱，伴奏改键盘。机房出线，我出人搬。说唱社的《北墙》，词改两句，鼓点键盘也能打。改词的人我请——宋辞。"
    "宋辞在角落里抬头。"
    voice "voice/ch5/ch5_0206_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两句。两句以内我接。"
    "说唱社长还想争，合唱队长先开口了。"
    "合唱队长：键盘版我们排一晚。行。"
    "说唱社长看看宋辞，又看看周叙，把到嘴边的“凭什么”咽了下去。"
    "说唱社长：……词别改烂了。"
    voice "voice/ch5/ch5_0207_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "改烂了你上台撕稿。"
    "没人笑，但屋里那股要炸的劲落了地。第二天宋辞把改好的两句送来，写在一张稿纸上；说唱社长念了一遍，念到第二句停住了。"
    "“墙再高，也挡不住月亮。”"
    "说唱社长：……这句行。这句真的行。"
    voice "voice/ch5/ch5_0208_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "行就行。别用“真的”形容，它经得起。"
    "散场后周叙把两张报销发票按节目名归档，一张一钉，边角对齐，会长连纸都要站得整齐。方远在旁边看着，羽毛压了压。"
    voice "voice/ch5/ch5_0209_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他用的是你们都想要的那个东西——“别给我添事”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这是本事。"
    voice "voice/ch5/ch5_0211_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这是预算。他把每个人的“添事”都提前结清了，剩下的当然只有“别给我添事”。"
    "周三下午，电工老赵来机房借转换头，周叙跟着来的。老赵一边翻抽屉一边跟他念叨线路的事，念到第三句，直起了腰。"
    "老赵：会长，你听得懂电？"
    voice "voice/ch5/ch5_0212_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "听不太懂。懂到不添乱的程度。"
    "老赵：那你比一半老师强。"
    "他借了头儿走，走到门口又回头补了一句。"
    "老赵：明天要是出岔子，先切总闸，闸在配电房左手第三块板。记住了？"
    voice "voice/ch5/ch5_0213_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "左手第三块。记住了。"
    "周五晚，礼堂。音响还是出了事故，电流声响了半分钟，像有人在麦克风里磨牙，台下骚动起来。周叙从侧台走了三步，做了三件事：让主持把下个节目提前，让电工切备用线路，自己站到调音台后面。他的手指在推子上动得很快，快得不像临场学的；三十秒后电流声没了，台下以为是个节目效果，还鼓了掌。"
    "事后方远问过周叙一句：备用话筒呢？"
    voice "voice/ch5/ch5_0214_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "三号。频点周四就对过。"
    voice "voice/ch5/ch5_0215_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你连频点都对？"
    voice "voice/ch5/ch5_0216_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "对频不用懂电，懂流程就行。出事的时间，永远不够现学。"
    "方远回来把这句原样抄进了本子，抄完在旁边画了个叉，又把叉涂掉。"
    voice "voice/ch5/ch5_0217_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这话我记下了，但我不服。流程防事故，防不了人。"
    "方远看出来了。"
    voice "voice/ch5/ch5_0218_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "备用线路在他手里。调音台在他手里。连电工的排班都在他手里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道排班？"
    voice "voice/ch5/ch5_0220_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "电工周三来机房借过转换头。他借头儿的时候说，明天听会长的。"
    "散场后五个社员各忙各的，周叙把活分到人头，谁的水、谁的线、谁守哪个门，一口气报完，没看名单。当晚说唱社的《北墙》登台，唱到改过的那句时，台下安静了两拍，然后掌声比别处密。宋辞没去看，他在侧台帮合唱队看谱子。陈朗挤到他身边，压低声音问。"
    voice "voice/ch5/ch5_0221_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那句词是你写的？挡不住月亮那句？"
    voice "voice/ch5/ch5_0222_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯。"
    voice "voice/ch5/ch5_0223_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为啥是月亮？我们夜探的暗号也是月亮！"
    voice "voice/ch5/ch5_0224_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "巧合。我写这句的时候，还没暗号。"
    "他说完自己顿了一下。"
    voice "voice/ch5/ch5_0225_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……好吧。也许不是巧合。我这个人，看见什么都往纸上搬。"
    voice "voice/ch5/ch5_0226_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "学生会三十多个人，他全记得名字。"
    voice "voice/ch5/ch5_0227_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大你记我生日吗？"
    voice "voice/ch5/ch5_0228_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "11月2日。你妹妹的是2月14日。"
    "陈朗愣住了，耳朵红了半边，忍不住又追问。"
    voice "voice/ch5/ch5_0229_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……老大你连这个都记？！"
    voice "voice/ch5/ch5_0230_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我记得你欠我的两句词。"
    voice "voice/ch5/ch5_0231_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "明天！明天一定交！就两句！"
    "晚会总结会上，周叙念总结稿，把每一样功劳都点了名。"
    voice "voice/ch5/ch5_0232_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我的功劳是大家的。线路是老赵的，谱是宋辞的，人是社员的。"
    "他点到自己，只有“统筹”两个字，一秒带过。散会时他顺手把两瓶没开的水留给了保洁阿姨。"
    voice "voice/ch5/ch5_0233_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "阿姨夜里扫地，渴了有水。"
    "阿姨：会长客气。"
    voice "voice/ch5/ch5_0234_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不是客气。是这本该早想到。"
    "散会后周叙发了一份表——学生会勤工俭学的工时表，谁搬了几次椅子、值了几班，一栏一栏。陈朗在名单上找到了自己：四次搬运，一次守门。"
    voice "voice/ch5/ch5_0235_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大，这钱是真的？"
    voice "voice/ch5/ch5_0236_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "真的。周五发。"
    "发工资那天有个小仪式，周叙逐个念名字，念一个递一个信封，信封上写着工时。念到陈朗时，他多停了半秒。"
    voice "voice/ch5/ch5_0237_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "陈朗。四次搬运，一次守门，全勤。"
    voice "voice/ch5/ch5_0238_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "全勤？！我有次迟到三分钟！"
    voice "voice/ch5/ch5_0239_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "迟到是因为帮医务室抬桌子。抬桌子也算工时。"
    "他把信封递过去，末了补了一句。"
    voice "voice/ch5/ch5_0240_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你妹妹的事，我记着。"
    "就这一句。陈朗捏着信封愣了愣，没敢问“记着”是什么意思。"
    "周五陈朗领了钱，没进小卖部，直接拐去了校门口的药店。我正好路过，看见他举着一盒遮疤贴在跟店员问价。"
    voice "voice/ch5/ch5_0241_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这个贴脖子上的，防水吗？要跑八百米的！"
    "店员：防水。你这尺寸得裁。"
    voice "voice/ch5/ch5_0242_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "裁！钱管够！"
    $ vn3_stage_reset()  # [vn3-wire]
    $ vn3_scene("bg classroom_day")  # [vn3-wire]
    "他买完把小票折了三折塞进袜筒，买什么、给谁用，一个字没提。回到教室，他把那盒遮疤贴从袜筒挪进铁皮铅笔盒，跟缴费单叠在一起。第二天早自习前，我瞥见他偷偷往自己膝盖上贴了一片——膝盖上有一道摔出来的旧疤。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你不是给会长买的？"
    voice "voice/ch5/ch5_0244_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "先在我腿上试试粘性！给老大买错了我赔不起！赔不起！"
    "他试完把贴片揭下来，捏了捏粘性，满意了，重新收好。一片遮疤贴两个用途，他自己都未必分得清哪个是主要的。我路过时看见了盒子里的一角蓝色：遮疤贴，八块五一盒。他没问，有些钱花在哪儿，问出来就是拆台。"
    "晚会散场，周叙最后一个走，检查了三道锁；第三道锁在哪儿，没人看见他检查了什么。晚上九点，我抱着一摞椅子垫路过行政楼，周叙进了行政楼。进门前他把围巾摘下来搭在臂弯上，这个动作很顺，顺得像做过一千遍；十点半他才出来，围巾又系了回去，系得比白天更紧。"
    "我盯着看了两秒。那条围巾的折痕和白天那条不一样，是新的，一条一模一样的新围巾——两条围巾，等于同一条围巾的两份备份。"
    "第二天是周日，傍晚他请大家吃炸鸡，塑料袋摆在活动室的桌上，油纸响。"
    voice "voice/ch5/ch5_0245_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "校长让我周末去家里帮忙整理资料。"
    voice "voice/ch5/ch5_0246_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "被训话还请客？老大你这心态我服。"
    voice "voice/ch5/ch5_0247_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "周末有炸鸡吃，不好吗？"
    voice "voice/ch5/ch5_0248_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "咬着鸡腿含混地问：老大，请客的钱哪来的？"
    voice "voice/ch5/ch5_0249_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "压岁钱。"
    voice "voice/ch5/ch5_0250_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你压岁钱这么厚？"
    voice "voice/ch5/ch5_0251_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈给的。"
    "他说得很快，快得像把一扇门关上。方远把自己那份装进袋子。"
    voice "voice/ch5/ch5_0252_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "机房宵夜。"
    "回机房的路上他咬了一口，又咬一口，才咽下去。"
    voice "voice/ch5/ch5_0253_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "老大给的炸鸡没有毒。我试过三份了。"
    "他用自己这套数据方式，一点一点吃着这份信任。周叙给每个人分了翅根，分到最后一块，推给了宋辞。"
    voice "voice/ch5/ch5_0254_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我吃不下。"
    voice "voice/ch5/ch5_0255_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那就放着。"
    "陈朗等了十秒，确认没人反对，把那块翅根吃了。宋辞没拦，耳朵动了动，又把翅根的骨头收在一张稿纸上包起来，扔进垃圾桶——纸上的事才作数，连骨头渣都算。"
    "打扫活动室的时候，我挪了一下那幅画。画框后面的墙板上有个小孔，圆的，边缘齐整，不像钉子眼：孔里带着螺纹，我用笔帽伸进去量了量深度，一节半，挂画钉不吃这么深。我掏出怀表想比一比，陈朗在门口喊我搬椅子，我把表和画都放回原处，退后两步看，画挂得比原来正。挂之前，我用粉笔在画框背面的左上角点了一个米粒大的小点，这是我自己的记号——画再被人动过，我一眼就能看出来。"
    "周一早上，我在活动室外的公告栏看见一张通知：下周三，校长约谈学生会主要干部，总结月度工作。通知旁边贴着晚会的喜报，“本次活动圆满成功”六个字下面，参与人员列了一长串。最末一行写着：统筹——学生会全体。“全体”两个字，写得比自己的名字大；周叙的名字挤在末尾，不细看找不到。我多看了一眼，把这一眼也记进了本子。通知的落款盖着校长的私章，章是圆的，比公章大一圈。"
    menu:
        "问周叙校长说了什么":
            $ know_zhou_polite = 1
            jump ch6
        "帮陈朗把晚会器材归库":
            $ know_chen_strong = 1
            jump ch6
        "帮方远排查监控盲区":
            $ know_cam_blind = 1
            jump ch6
        "陪宋辞把废稿誊清楚":
            $ item_song_draft = 1
            jump ch6

label sc_7592b07_CH6______:
    label ch6:  # 📍 标记点
        $ vn3_unlock_chapter("ch06")  # [vn3-progress] 章节解锁 ch06
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    "入秋第一场冷雨下了两天，雨停那天，陈朗的鼻炎准时发作——他自己说是“节气性”的，方远说节气没有这么准。他是骑车来的，六点五十，车筐里放着一个饭盒：小满的早饭，他顺路送到了小学门口。他讲过那个画面：小满趴在铁栏杆上，隔着栏杆喊“哥跑慢点”。"
    voice "voice/ch6/ch6_0256_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我从来没跑慢过。我做不到慢！"
    "但那天他推着车走了一截，走到栏杆尽头才上车。早自习前，他把煮鸡蛋掰成两半，一半放在我桌角。"
    voice "voice/ch6/ch6_0257_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "体育生吃不完。吃不完。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你小满呢？"
    voice "voice/ch6/ch6_0259_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她？她一份占三份！雾化做了还嗷嗷要鸡腿。"
    "他讲起小满的一天，按训练表一样的顺序讲：早晨六点半雾化，面罩是蓝色小熊的，八块五，他买的；七点上学，书包比她人宽；下午点滴，扎三针才扎上。这些事他闭着眼能背，因为每一天都是他排的；他自己画了一张作息表贴在课桌角上，六点半雾化，七点早读，十二点四十替小满订外卖药，十三点零五午休，十四分钟——这个午休时长也是试出来的。"
    voice "voice/ch6/ch6_0260_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "睡多了下午困，睡少了脾气爆。十四分钟，试出来的，试了半个学期！"
    voice "voice/ch6/ch6_0261_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "扎的时候她数呼吸！你听过没？小孩数呼吸跟数圈一个数法！呼——吸——呼——吸，跟口号似的！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "她数自己的？"
    voice "voice/ch6/ch6_0263_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "数我妹数不明白，是我数！我替她数，数完打电话告诉她今天比昨天快两下！快两下就是要加药的意思！"
    "他说这些的时候，脚在桌子底下跟着数拍，像在跑一圈看不见的步点。"
    "第二节数学课发卷子，陈朗的停在59分。他折了个纸飞机举起来，全班又笑；他没有扔，把纸飞机展开抚平，塞回抽屉，塞之前把59那个分数朝里扣着。数学老师让课代表传话：周五放学，补考。陈朗回头应了一声补，喊完又摸了下鼻子，这次没有喷嚏跟着。他的抽屉里塞满纸巾，揉鼻子揉得鼻尖通红；用过的纸巾他没扔，按周叠成一沓一沓，码在抽屉左边，像砌砖。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你留着这个干什么？"
    voice "voice/ch6/ch6_0266_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "攒着。攒够一抽屉，看看这学期我病了多少回。上学期攒了一抽屉半。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "一抽屉半是多少？"
    voice "voice/ch6/ch6_0268_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没数！数了就没意思了！没数才有意思！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……这我一时接不上。"
    "这个逻辑我没接住，但陈朗说“没数才有意思”的时候尾巴是平的——他自己信这个。"
    "课间，方远把我叫到走廊尽头，开口就问。"
    voice "voice/ch6/ch6_0270_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你天天跟他同桌。问你个事——他每天三点，去哪儿？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "加练，他下午常泡训练场。"
    voice "voice/ch6/ch6_0272_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "加练表我看过。周三周四下午有加练。周一、周二、周五的三点呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……我没跟过，回头帮你留心。"
    voice "voice/ch6/ch6_0274_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我也没说让你跟。数据自己会说话，腿也是。"
    "他从兜里掏出一张便签贴在我的记事本上。这已经是第三条，前面的我都留着——"
    "“周一15:03，陈朗出教学楼，往行政楼方向。”“周二15:01，同上。绕了打印店。”"
    voice "voice/ch6/ch6_0275_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "发事实的方式很死板：时间，动作，方向，没有形容词，没有猜测。他自己说过：形容词是意见的走私。"
    voice "voice/ch6/ch6_0276_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "以后每天一条，我只发事实，不带结论。你自己下判断。"
    "接下来那几天的“每日一条”，记录越走越准。"
    "“周三15:02，陈朗进行政楼后门。停留两分半。”"
    "“周四15:03，同上。手里多了一个信封。”"
    "“周五15:05，同上。没停留，直接进。”"
    "每一条都没有“但是”。事实摆到第五天，“但是”就自己长出来了。我收好五条，回了一条：你发这些，是帮我，还是替你自己壮胆？方远回得很快。"
    voice "voice/ch6/ch6_0278_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "都是。数据不挑用途。"
    "隔了一分钟，他又补了一条。"
    voice "voice/ch6/ch6_0279_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "另外——你信陈朗，我不拦。但把这三条留着。哪天你改主意，别让我从头再查。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不会改。"
    voice "voice/ch6/ch6_0281_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那最好。改主意的人最费服务器。"
    "最后这条是方远式的玩笑，我盯着看了两遍，才确认他在开玩笑。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你从什么时候开始发的？"
    voice "voice/ch6/ch6_0283_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "今天。以前我觉得没必要。现在——两个记录断档，我觉得有必要。"
    "下午英语听写，陈朗的喷嚏把全班卷子震得抬头。英语老师扶了扶眼镜：体育生，不容易。全班笑，陈朗抽了三张纸巾擤鼻子，擤完继续写，写错了三个单词。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "上次跟踪校长，你到底看见什么了？"
    voice "voice/ch6/ch6_0285_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "真就去了旧校舍。没别的，没别的。"
    "他摸了一下鼻子，紧接着打了个喷嚏，又打了两个。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……哦，鼻炎。"
    "方远在旁边收拾书包，拉链拉得很慢。"
    voice "voice/ch6/ch6_0287_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说谎的人爱重复细节。他重复的是“没别的”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他鼻炎也是真的。"
    voice "voice/ch6/ch6_0289_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "鼻炎可以是真的，“没别的”可以是假的。两件事不冲突。"
    $ vn3_focus("linmo")  # [vn3-wire]
    "想起哥哥教他的话：看人先看手。他看了陈朗的手：粉笔灰，纸巾屑，训练磨出的茧，没有别的东西。"
    voice "voice/ch6/ch6_0291_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "可他鞋上的红砖屑，你上周也看见了。"
    "走廊尽头，方远把三枚U盘从颈绳上摘下来，在手心里排了排，又原样挂了回去。"
    voice "voice/ch6/ch6_0292_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "别问编号。问了我就得重新编一遍。"
    "中午的食堂，陈朗打了红烧狮子头，往宋辞碗里拨了半个。隔了两天，体育组的老教练把陈朗叫住，当着我的面。"
    "老教练：你小子，跑姿是我带过的里最省的。别人用力十成出七成，你出九成半不喘。"
    voice "voice/ch6/ch6_0293_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那不好吗？"
    "老教练：好。省下来的力气，得知道自己往哪儿使。别让人当傻子使。"
    "他说完拍了拍陈朗的肩。陈朗没听懂后半句，我听懂了。"
    voice "voice/ch6/ch6_0294_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "荤的！补铁！"
    "宋辞捏着筷子没动，那半个狮子头在他碗里待了整整一顿饭；收餐盘的时候，陈朗自己端走，就着饭吃了。"
    voice "voice/ch6/ch6_0295_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他不饿。他从来不饿，饿了也不知道自己饿。"
    "放学陈朗被体育组叫走，说三点有一节加练。他跑到教室门口又折回来，从兜里掏出半包肉干放在我桌上。"
    voice "voice/ch6/ch6_0296_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "上次夜里的封口费。补上的。"
    "他放完就跑，尾巴摇得很快，他不知道自己可疑。跑出门口前，他把一沓纸塞进书包侧袋，动作快了半拍，纸的边角印着表格线。方远后来瞥过一眼：教务处的制式纸，他连教务处的纸都拿得到。纸是小事，小事成串，就是路。"
    "还有一件小事：陈朗的补考排在周五放学，和搬箱子同一个时段。课代表说，是老师排的，哪位老师，没说。肉干下面压着一张缴费单的复印件，八万，抬头是个名字：陈小满，先心病，瓣膜。日期是上个月的，纸角卷了，像被人反复捏过。"
    "中午我用机房外的查询机查了先心病手术的均价，八万是保守数。那张缴费单的复印件是陈朗自己复印的，教务处大妈提过一嘴。"
    "大妈：他要复印两张，我说一张够了吧？他说万一丢了呢。我就给他多印了一张——留个底，孩子丢了单子可就抓瞎了。"
    "大妈从抽屉里摸出那多印的一张给他看。"
    "大妈：喏，我替他留着。这孩子，跑来跑去的，总得有人替他留个底。"
    "我把页面存进了记事本——抄下来的，不是截图，纸上留档。"
    "傍晚两人分吃一个面包的时候，陈朗说过一段自我鉴定。"
    voice "voice/ch6/ch6_0298_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我这人，腿快，脑子慢。所以腿总是先到，脑子后到。到的时候事已经办完了，我一看——嘿，办完了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你以后让脑子先到。"
    voice "voice/ch6/ch6_0300_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "脑子先到就跑不快了！脑子一转，腿就沉！一转就沉！"
    "他说得理直气壮。这段自我鉴定后来每一句都应验了，只是应验的顺序，跟他说的反着。"
    "傍晚，陈朗补考回来，脸上没表情，进教室第一件事是把卷子塞进抽屉最底下。补考是下午四点，考完他又去了训练场——训练组把加练排在五点，名单是训练组定的，他不敢不加。老教练看完成绩单，把加练划了。"
    "老教练：今天不加。回去睡觉。"
    voice "voice/ch6/ch6_0301_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "加练——"
    "老教练：睡觉！补考的孩子脑子不好使，睡足了脑子才好使！"
    "陈朗真的回去睡了。睡前他给家里打了个电话，报了分数；报完在电话那头听了十秒他爸的呼吸声，没等爸开口，先说了一句。"
    voice "voice/ch6/ch6_0302_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "爸，我没事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这回补考，过了没有？"
    voice "voice/ch6/ch6_0304_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "61。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "过了就是过了。"
    voice "voice/ch6/ch6_0306_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……过了就是过了。"
    "他把这句话重复了一遍，像在说服自己，然后从抽屉里抽出半沓纸巾砖，抽出最上面那沓，扔进了垃圾桶。一抽屉半，变回一抽屉。"
    menu:
        "相信鼻炎的说法":
            $ know_chen_sneeze = 1
            jump ch7
        "去数他抽屉里的纸巾":
            $ know_chen_tissue = 1
            jump ch7
        "告诉方远你的怀疑":
            $ flag_suspect_chen = 1
            jump ch7
        "替他付肉干钱":
            $ know_chen_sister = 1
            jump ch7

label sc_14874563_CH7______:
    label ch7:  # 📍 标记点
        $ vn3_unlock_chapter("ch07")  # [vn3-progress] 章节解锁 ch07
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg archive_room_day")  # [vn3-wire]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    $ know_li_sketch = 1
    "李砚是美术社的，安静，画速写，两周前起没来上学。这次没等到三周，方远周四就查到了：课停了，饭卡停了，床位退了。失踪当天，高二（3）的班会上，班主任念了一句话：如果有李砚的消息，请告知。念完全班安静了几秒，然后有人问：老师，他的画还留吗？"
    voice "voice/ch7/ch7_0307_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "留。"
    "没人接话。美术社在旧楼一层，画架林立。社长是只壮硕的獾，围裙上全是洗不掉的颜料点子，他把李砚的画袋捧出来的时候，两只爪都在抖。"
    "社长：画袋给他留着。他回来就得用。方远接过袋子，没有接他那个词。"
    voice "voice/ch7/ch7_0308_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "警方。家长报过，备案查无此件。交给谁？"
    "社长张了张嘴，半天没答上来。"
    "社长：他是我带过最静的学生。静得……我以为他没在听。结果他全画下来了。"
    "李砚的画架上还钉着一张没画完的管道，社长不让动。"
    "社长：画到一半的东西，动了就不是他的了。"
    "方远给画袋挂了个标签，编号015。社长说，李砚最近画得很勤，画的全是管道，一张接一张。"
    "社长：我说他，画点别的吧，考学要交静物。他说，管道还没画完。"
    voice "voice/ch7/ch7_0309_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "什么管道没画完？"
    "社长：我也这么问他。他说，图没拼全。"
    "社长还记得李砚家里的事——家里开裱画店，城东，铺子不大，金字招牌。李砚失踪前一星期，回店里要过一卷牛皮纸，整卷。李砚断档两周那天，社长去了一趟裱画店，金字招牌底下的门脸换了季，秋天裱秋景，来客不少。社长的原话：他爸妈没哭，就是在卷一幅画，卷了三个小时，卷完铺子接着开门。"
    "社长：我坐了一下午。走的时候他爸送我，说了一句话——“我儿子画的管道，你们要是知道是什么，麻烦告诉我。”"
    "社长说到这儿，把围裙上的颜料点子挨个抠了抠。"
    "社长：我到现在也不知道。所以我让他那个画架，谁都不许碰。"
    "社长：裱画店的娃，要牛皮纸干什么？包书？包书用不着整卷。"
    "活动室开会开到十一点，方远先开了口。"
    voice "voice/ch7/ch7_0310_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "两个了。同样的模式。"
    "他把两案的断档日期并排写在白板上：三周，两周。宋辞盯着那两个数字看了很久。"
    voice "voice/ch7/ch7_0311_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "如果间隔在缩短，下一个不会是两周。"
    voice "voice/ch7/ch7_0312_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "会是多少？"
    voice "voice/ch7/ch7_0313_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "算不出来。但方向是短的。"
    "没有人接话，这是算术。宋辞排时间线排到这里，笔停了。"
    voice "voice/ch7/ch7_0314_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "排到这里，我的手会先冷。"
    voice "voice/ch7/ch7_0315_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "冷？天气不冷。"
    voice "voice/ch7/ch7_0316_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不是怕。是提醒。"
    "他把手拢进袖口，拢了一下，又拿出来继续写。写完的数字比前面的工整——越危险的地方，他的字越规矩。白板上，两个日期之间，宋辞画了一条向下的箭头，箭头没有终点。"
    "周叙把一沓打印好的表格推到桌子中间。"
    voice "voice/ch7/ch7_0317_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我们把能查的都查一遍。方远管数据，陈朗管腿，宋辞管时间线，林默——你观察力好，管人。"
    "陈朗第一个拍桌子表态。"
    voice "voice/ch7/ch7_0318_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没内鬼！要真有，我第一个不答应！"
    "宋辞把这句话记进了本子。方远看窗户——窗外是机房的方向；我看周叙的手——那只手在桌子底下，攥了一下，又松开。只有周叙没表态，他给每个人续了水。续到方远那杯，方远没接。"
    voice "voice/ch7/ch7_0319_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "水我喝。话我留一半。"
    voice "voice/ch7/ch7_0320_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……好。"
    "他没追问“留的一半”是什么。我后来想，那半句，两个人各自收了。"
    voice "voice/ch7/ch7_0321_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我自己排。我不进你们的排班表。"
    voice "voice/ch7/ch7_0322_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……好，交给你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么这么分？"
    voice "voice/ch7/ch7_0324_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "各人干各人的事。分工清楚，才不会互相怀疑。"
    "他转着笔，笔在第三圈掉在桌上，滚了两下；没人去捡，周叙自己捡起来，笔帽上的漆掉了一块。宋辞把那块漆捡走，夹进了本子。"
    voice "voice/ch7/ch7_0325_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "漆。跟画材一个待遇。"
    "当晚十点，方远把我单独叫到机房，墙上贴了一张新表，两案五项对照——"
    "断档方式：同为“记录停、卡停、床位退”。备案：同为查无此件。门禁：许闻最后一次进门，李砚最后一次进门，都无出门记录。宿舍：同为床位退。社团：一个竞赛班，一个美术社。"
    voice "voice/ch7/ch7_0326_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "五项全同。剩下唯一的差别——"
    "他的笔尖在最后一行点了点。"
    voice "voice/ch7/ch7_0327_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他们失踪前，都进过校长办公室。许闻有访客单。李砚的访客单，我还没调到。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "门卫室的本子会“换页”——你等着换页？"
    voice "voice/ch7/ch7_0329_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "旧页被撕。新页总得写。写完总要换。"
    "他盯了三天，周三那天门卫室换了新本子。方远借故进去登记自行车棚的事，翻到了旧本子没撕干净的那半页——行政楼访客登记，李砚，十月十日，事由：送社旗。"
    voice "voice/ch7/ch7_0330_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "送社旗。他给行政楼送社旗？美术社的旗在社长那儿，从来没进过行政楼。"
    "他把这半页拍了照，编号009。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "需要多久？"
    voice "voice/ch7/ch7_0332_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "看门卫室的本子什么时候“换页”。"
    "散会后我落在最后，去关窗。关窗前他在窗边站了一会儿：操场上空无一人，跑道的白线在暮色里淡下去，远处的旧校舍黑着，只有二楼一格窗泛着光，很淡，像有人打着手电在里头走。他看了一眼，把窗关上了。走廊尽头，周叙和贺明远站在一起，校长的翎羽在灯下泛灰白，袖扣一闪一闪；校长说话的时候，拍了拍周叙的肩，周叙的尾巴纹丝不动，一下都没动。"
    $ vn3_focus("linmo")  # [vn3-wire]
    "在窗边看了个完整的：周叙进走廊时步频和平时一样，跟校长说话时手贴着裤缝，出来时步频慢了——同样的走廊，进去用了一分钟，出来用了一分四十。只听到半句。"
    voice "voice/ch7/ch7_0334_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "……周末来家里吃饭。"
    voice "voice/ch7/ch7_0335_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "好的，校长。"
    "我进去的时候步频正常，我掐了怀表——连头带尾，一小时二十分钟；出来那一段，步子明显慢了，一分钟的路走了一分四十。周叙转身看见了我，我站得很直，背挺得像被人量过。"
    voice "voice/ch7/ch7_0336_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "校长让我周末去家里帮忙整理资料。你回宿舍？一起走一段？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不用，我等方远。"
    voice "voice/ch7/ch7_0338_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……好。路上小心。"
    "他走得比平时慢。当晚我路过学生会，看见周叙还没走，台历摊在桌上，十月那页画得密密麻麻，周六那一格写着“家宴”两个字，两个字被横线划掉了，划得很整齐；但划掉不等于不去，第二天他还是去了。台历旁边压着一沓打印纸，最上面一张是空白的表格，表头印着“校外集体活动安全须知”，跟夜探那次贴墙上的是同一张。我把这张也复印了一份，压在台历下面。"
    "回活动室之前，他绕到李砚的课桌。桌面空了，名牌还在，抽屉没锁。周叙路过教室时在门口放了一袋橘子，纸条上写：运动会要用的，先放你们这儿。橘子跟运动会没关系，谁都知道。陈朗分了四个，一人一个，皮都剥好了才递；剥皮的功夫，他把橘子筋也挑了。"
    voice "voice/ch7/ch7_0339_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "挑了筋不苦。不苦。"
    "抽屉最上面是废纸，中间是练习册，最底下压着一本速写本，硬壳，边角磨圆了。宋辞翻开第一页，停住。"
    voice "voice/ch7/ch7_0340_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "管道。又是管道。"
    "第一页是下水道，第二页是通风井，第三页起笔就乱了——线条拧在一起，像没写完的字。方远翻到最后，合上本子。"
    voice "voice/ch7/ch7_0341_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "照着什么画的，才是问题。"
    "本子中间夹着一张纸，边缘是撕的，撕口参差，撕掉的部分不大——和密室墙上那些照片，一样的撕法。我把方远拍的照片翻出来对着速写本比：十九颗钉子，十九张照片，速写本里能对上走向的，数来数去只有五张。李砚画了五张，就没机会再画了，剩下十四张还钉在墙上等他。"
    "剩下的半张纸上有半个圆规印，美术生打格用的；印的中心点不在纸上，在纸的边缘外。半张纸只是那张图的一角，剩下的，要么在李砚的画袋里，要么在密室的墙上。"
    "我把速写本收进柜子，给柜门上了第二道锁——宋辞的锁旁边，多了他的一把。"
    voice "voice/ch7/ch7_0342_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两把锁，两把钥匙。谁先到谁开。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你倒是不怕我私吞。"
    voice "voice/ch7/ch7_0344_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你要私吞，就不是你第二天还我稿纸的人了。"
    "回活动室的路上他绕过公告栏，文学社那张招新海报——“写字的人”——被风吹卷了角；他伸手把角压平，压的时候指尖沾了一手浆糊的凉。下楼时陈朗跟他并肩，忽然没头没脑地来了一句。"
    voice "voice/ch7/ch7_0345_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那画我看着眼晕。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "眼晕，还是眼熟？"
    "陈朗想了想，答得很快。"
    voice "voice/ch7/ch7_0347_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "眼晕。就是眼晕。"
    "普通的回答，我还是记下了——我最近什么都记。睡前我把哨子从兜里掏出来看了一眼，夜探那晚的哨子，我拴了半个月，没吹过一次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哨子留着干什么？"
    voice "voice/ch7/ch7_0349_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "提醒。哪天要用哨子了，说明我们已经散了。"
    "他说完把铅笔插回本子，哨子贴着封皮，不响了。"
    menu:
        "改口跟他走一段，路上问校长那半句话":
            $ know_zhou_cover = 1
            "他答“校长让我周末去家里整理资料”，答得太快，像背过。"
            jump ch8
        "装作没看见，先不动":
            $ flag_lin_silent = 1
            "之后周叙每句话他都多记一笔，记到后来在会上替人作保那天，手会抖。"
            jump ch8
        "把走廊里看到的告诉方远":
            $ flag_fang_watched = 1
            "方远“哦”了一声，第二天起自己排班表，不借我的眼睛。"
            jump ch8
        "把速写本借给陈朗":
            $ know_chen_trust = 1
            "他抱着本子回宿舍，第二天说：“我看了一夜。越看越像咱们训练馆。”"
            jump ch8

label sc_2343e2dc_CH8______:
    label ch8:  # 📍 标记点
        $ vn3_unlock_chapter("ch08")  # [vn3-progress] 章节解锁 ch08
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg lab_room_night")  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    $ know_xuwen_classmate = 1
    "下午我的手机震了一下，没有称呼，没有标点，只有一行字。“21:00 机房 带记事本”"
    $ vn3_focus("linmo")  # [vn3-wire]
    "回了两个字：为什么。方远没回，这是他的规矩——约你，就是答案的一部分。机房在实验楼三层，是全校唯一一间空调全天不关的屋子，门口贴着一张便签：进门先看进度条，字是方的，笔画像打印出来的。林默进门第一眼看的进度条是绿的，在爬；第二眼才看见方远——屏幕的冷光里，他的影子落在墙上，键盘被敲得像啄米。"
    "来机房之前，我在楼梯间坐了二十分钟看人。二十分钟里进楼七个：三个抱作业的，两个拿饭盒的，一个找老师的，最后一个背着双肩包，包带勒得很紧。他没猜那是谁，把七个人的样子都记了。上楼，敲门，门里说：进。"
    "机房比我想象的小。两排桌子，一排服务器机柜，机柜顶上贴着一张手绘的平面图——全校监控点位，红笔画了七个圈。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "红圈是什么？"
    voice "voice/ch8/ch8_0352_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "盲区。七个。活动室一个，旧校舍后门一个，行政楼楼梯拐角一个。其余四个，是资金的产物——没钱装。"
    "机柜旁边有一面墙，我进来时没注意，这会儿才看清——一面文件袋墙。透明的袋子排成五行六列，每个袋子上贴着标签：001，许闻照片。007，回执。008，食堂帧。012，IP截图。013，空。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "013空着——你说过，留给坏消息。"
    voice "voice/ch8/ch8_0354_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "现在还是空的。好消息。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这面墙像什么？"
    voice "voice/ch8/ch8_0356_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "案卷。我们楼的门牌写的是“数据恢复”，还没注册。等注册下来，这些袋子就是第一批库存。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁注册？"
    voice "voice/ch8/ch8_0358_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "以后的事。"
    "他报盲区像报天气，报完把屏幕转过来。屏幕上是一张时间表，全是同一个名字。"
    voice "voice/ch8/ch8_0359_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "周叙。这个月，进出校长办公室二十六次。集中在周日晚上和周三下午。"
    "他把画面停在其中一个周日，23:41。周叙从办公室出来，怀里抱着一只纸箱。"
    voice "voice/ch8/ch8_0360_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "四次。都抱着箱子出来。箱子不大，但用了手推车。"
    "他把两次打印的时间表钉上墙：左边周叙26次，右边陈朗15:00。两颗钉子，一颗高一颗低。四次里三次，周叙带着同一把伞，晴天；那把伞不遮雨，遮镜头。"
    "还有一个细节，方远放到最后。画面里的周叙出办公室后没有立刻走，他在走廊的窗前站了一分钟，对着窗外——窗外什么都没有，就是操场。"
    voice "voice/ch8/ch8_0361_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数窗户的人。他在数灯。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数灯干什么？"
    voice "voice/ch8/ch8_0363_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据不说。但数数的人，心里有一张更大的表。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他是会长。校长找他做事，正常。"
    voice "voice/ch8/ch8_0365_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "正常。会长帮校长搬周日深夜的纸箱。"
    "他的羽毛炸开又压平，压了两次。"
    voice "voice/ch8/ch8_0366_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据不会骗人。你们随意。"
    "屏幕切到另一段影像，不是监控，是食堂的旧录像备份——三周前，许闻最后一次出现在画面里。他端着餐盘在排队，跟前面的人说话，笑了两次。"
    voice "voice/ch8/ch8_0367_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你看他跟谁说话。"
    "我盯着看。画面抖，那人只露出半边背影：校服，普通，个子比许闻高半头。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看不清。"
    voice "voice/ch8/ch8_0369_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我也看不清。我逐帧看了七遍。他没转头。"
    "方远把这一帧洗了出来，贴在墙上的001号文件袋旁边。"
    voice "voice/ch8/ch8_0370_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "贴墙是给他看的。他要是回来，第一眼就知道——有人在查。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他知道会回来吗？"
    voice "voice/ch8/ch8_0372_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我不知道。但墙知道有人没走。"
    "方远把这一帧单独存了出来，编号008。屏幕又切到另一组画面：下午三点，陈朗，绕路，经过校长办公室后门。"
    voice "voice/ch8/ch8_0373_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这个呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……也正常？"
    voice "voice/ch8/ch8_0375_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一个正常，两个正常，三个呢？"
    "我替陈朗说了一句。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他只是跑腿。"
    voice "voice/ch8/ch8_0377_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "跑腿也是腿。腿会带他去哪儿，数据都记着。"
    if flag_suspect_chen:
            "屏幕角落，陈朗的路线图外多了一个红框——名字是我给的。"
    "方远把那个红框描粗了一号，我的怀疑，他照单全收。他没等回答，从颈绳上摘下一枚U盘插进机器；三枚U盘在桌面上排成一条线，间距一样，像用尺子量过。"
    voice "voice/ch8/ch8_0378_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "003在用。004在我家。005——你们找不到的地方。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么跳着编？008、012都有了，中间的呢？"
    voice "voice/ch8/ch8_0380_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "编号跳，是有东西进过档案又被清出去。013我留着——给坏消息。"
    "013的标签是新的，胶带四角压得很平。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你给坏消息做了防尘？"
    voice "voice/ch8/ch8_0382_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "做的是防灰。灰会让标签看不清——坏消息认不出自己的家，会走错门。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "坏消息还要留号？"
    voice "voice/ch8/ch8_0384_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "坏消息最占地方。不给它留号，它来的时候你连柜子都腾不出来。"
    "我决定不去琢磨这句话，这句话琢磨起来，会让人睡不着。"
    voice "voice/ch8/ch8_0385_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "许闻是我初中同桌。他考进来，三个月，记录全停。我是从查他开始的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你没说过。"
    voice "voice/ch8/ch8_0387_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你们没问。"
    "他把一枚U盘拿起来，又放下，停了一下。"
    voice "voice/ch8/ch8_0388_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "初中的时候我们一起拆过一台旧电脑。螺丝他收着，说以后装回去用。他借走我的显示器，还没还。"
    voice "voice/ch8/ch8_0389_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "竞赛班第一课，他教我的——所有结论写下来，不许只存在脑子里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "许闻被叫去过办公室吗？"
    "方远把一张访客单推过来。许闻的名字在最后一行，日期是他断档前三天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你没说过。"
    voice "voice/ch8/ch8_0392_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你们没问。"
    voice "voice/ch8/ch8_0393_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "可他自己的结论，一条都没写下来。人没了，结论也没了。所以我替他写——从出事那天起，一天一条。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以你存三份。"
    voice "voice/ch8/ch8_0395_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我存的不止三份。"
    "他把颈绳上的三枚U盘挨个点了一下。"
    voice "voice/ch8/ch8_0396_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "003在机器里，004在我家，005在……一个你们找不到的地方。"
    "风扇把他的黑羽吹起一层细毛。入秋了，活动室的凳子上开始粘毛，谁的都有。走廊里传来脚步声，是电工老赵，抱着工具箱路过，探头看了一眼。"
    "老赵：小方，你这屋的灯又要坏了，闪。"
    voice "voice/ch8/ch8_0397_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我报修过两次。"
    "老赵：报修单我见过。压在总务处最底下——报修的多了，排队的也多了。"
    "老赵走了。方远看着那盏灯看了一会儿。"
    voice "voice/ch8/ch8_0398_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "报修这种事，看谁报。我报，排队。有的人报，当天来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "有的门只为有的人开。"
    voice "voice/ch8/ch8_0400_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "门没有意见。开门的人有。"
    "他把墙上的盲区图揭下来，翻到背面。背面还有一张图——三条报修通道的流程图，学生会、总务处、物业，箭头画得密密麻麻。"
    voice "voice/ch8/ch8_0401_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "三条道通到一间屋。屋里的章，只有一枚。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道有人当天来？"
    voice "voice/ch8/ch8_0403_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "旧校舍后门的监控，报修第二天就换新的了。走的谁的名，单子上没写。"
    "两个人都没再说话，灯还在闪，两秒一次，很守规矩。方远递给我一枚哨子——夜探那晚剩下的那种。"
    "聊到后来，我提了一句：这些，宋辞说不定早就注意到了。方远的羽毛抖了一下。"
    voice "voice/ch8/ch8_0404_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "宋辞的本子，右栏比我的墙齐全。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那要不要——"
    voice "voice/ch8/ch8_0406_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不要。他要是注意到了，他自己的方式会递出来。我们别打草。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怕蛇？"
    voice "voice/ch8/ch8_0408_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我不怕蛇。我怕草动了，蛇没动——那说明还有第二个人在草里。"
    voice "voice/ch8/ch8_0409_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你那份，一直没还。"
    "我把哨子收进怀表旁边那个兜。方远的语气平得像在念库存表，可我知道，这枚哨子从那晚起就一直挂在方远的颈绳上，编号006。"
    "晚自习铃响了，方远把我送到楼梯口。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这些……要不要告诉周叙？"
    voice "voice/ch8/ch8_0411_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你问这个，说明你已经猜到“不告诉”的理由了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "会长的身份摆在那儿——26次，纸箱，晴天带伞。告诉他，他要么解释，要么处理。"
    voice "voice/ch8/ch8_0413_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "对。处理这个词，是他的词。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那陈朗呢？"
    voice "voice/ch8/ch8_0415_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "陈朗不构成威胁，所以暂时安全。周叙构成威胁吗——我不知道。我不知道的事，我不说。"
    "他关了机房的灯，黑暗里只剩服务器的呼吸灯，绿的，一个一个。走的时候，他在走廊里回头看了一眼：那盏灯还在闪，两秒一次；方远说要修，报修单压在总务处最底下。灯不会自己好，但闪着的灯有个用处——每次闪，都在提醒有人还没睡。我下楼的时候数了闪的次数，十七次。"
    "——林默的记事本：10月27日。周叙，26次，多在周日和周三，抱箱出来四次，手推车三天换了新胎，晴天带同一把伞。许闻食堂录像，跟一个看不清的人说话，编号008。许闻断档前三天进过校长办公室——访客单。盲区七个，旧校舍后门在列；报修排队看人——有人当天来。方远：013留给坏消息。哨子，编号006，一直挂在他颈绳上。"
    menu:
        "让方远继续查":
            $ flag_fang_active = 1
            jump ch9
        "让方远先停手":
            $ flag_fang_paused = 1
            jump ch9
        "去问周叙这26次":
            $ know_zhou_excuse = 1
            jump ch9
        "去问陈朗三点的去处":
            $ know_chen_threepm = 1
            jump ch9

label sc_29f5f047_CH9_______:
    label ch9:  # 📍 标记点
        $ vn3_unlock_chapter("ch09")  # [vn3-progress] 章节解锁 ch09
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg cafeteria_day")  # [vn3-wire]
        $ vn3_bgm("day")  # [vn3-wire] bgm:day
    "方远把陈朗15:00的那张图洗进我脑子里之后，我连续三天没动。第三天周二，他决定亲眼去看一次——数据是方远的，眼睛是他自己的。下午两点五十，我站到了操场边，塑胶跑道晒了一天，味道往上翻，狼的鼻子受罪。"
    "站位是挑过的。哥哥教的第三招：看风向。站下风口，气味和声音都过来；站上风口，只有画面。我选了下风口，选完在原地站了三分钟，让风把他的味道先送出去——先让对方闻见你，你就不算埋伏。"
    "陈朗在起跑线上跺了两下脚，蹲下去摸了摸鞋带，起跑。我掐着怀表数圈，第八圈比第一圈慢了两秒——训练量大，人在硬撑。看台的角落里散落着别人落下的东西：一只号牌、半截护腕、一只没人认的拖鞋；陈朗跑完把三样都捡了，放在看台入口的失物箱旁边。"
    voice "voice/ch9/ch9_0416_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "丢东西的人回来找，找得到。找不到东西的人，找得到东西。"
    "这句话语法不通，但东西都归了位。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连失物都管。"
    voice "voice/ch9/ch9_0418_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑得快，就得跑腿多。天生的命！"
    "间歇跑的组数是教练哨定的，哨响一组，哨停一歇。第五组结束后，教练收了哨，陈朗自己又跑了两组。老教练在场边看见了，没吹哨制止，只喊了一句。"
    "老教练：省着点！你的力气是分期付款的，别一次付清！"
    voice "voice/ch9/ch9_0419_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "最后两组！最后两组！"
    "教练摇摇头，跟旁边的助手说：这孩子，把跑道当床，不睡踏实不下来。间歇跑中间有九十秒休整，休整里陈朗也没闲着——他蹲在新队员旁边，纠正人家的摆臂。"
    voice "voice/ch9/ch9_0420_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "肘别往外飞！飞出去的都是浪费！你看我——（他摆了两下）——贴着身子走！"
    "新队员学得歪歪扭扭，陈朗不恼，蹲下去把人家的鞋带也系了。我在旁边看着，这个人的耐心跟他的鼻子一样，是天生的。"
    "三点整，训练散了。陈朗没回宿舍，拐去了行政楼后门。门卫室的老头在打盹，收音机里放着评书，登记本翻开着，摊在窗台上，梦里咕哝了一句：又是那个跑步的……最后一页的访客栏全是空白，但空白页的边上，订书针眼排成两行——有人撕过登记页，撕得很整齐。我伸手摸了摸针眼，纸茬是新的。"
    "傍晚出训练场前，陈朗在单杠下站了一会儿。腿今天练完了，他给腿放假，上肢补练——引体向上，十个一组，三组；手上没戴护掌，茧够厚。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "教练让你加的？"
    voice "voice/ch9/ch9_0422_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "腿是腿，胳膊是胳膊。腿今天练完了，胳膊还没上班！不能让胳膊白拿工资！"
    "那天的第五条简报，比前四条都短。“周四15:07，陈朗出后门。手里多一个白袋子，印红十字。”"
    "红十字，药袋。我把这一条看了三遍：药袋——他去帮谁拿药？宋辞？小满？还是他自己？右栏添一行：红十字袋，未解。"
    "小卖部的阿姨正在门口收晾着的抹布，看见陈朗出来，搭了句话。"
    "阿姨：又去搬东西啊？"
    voice "voice/ch9/ch9_0423_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "嗯！勤工俭学！"
    "阿姨：勤工俭学，好。你爸妈知道吗？"
    voice "voice/ch9/ch9_0424_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我爸说钱他出。"
    "阿姨：那你图的什么？"
    voice "voice/ch9/ch9_0425_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……图个自己挣！"
    "他答得很快，快得像抢答，答完拎着奶茶走了，没回头。回训练场的路上，陈朗在小卖部买了两瓶水，一瓶自己喝，另一瓶递给门卫室的老头。"
    voice "voice/ch9/ch9_0426_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "大爷，无糖的。你血压高，甜的不能沾。"
    "老头接过去，拧开，没说话，摆了摆手。我看在眼里，这个人记得每个人的禁忌。右栏又添了一条。"
    "“陈朗给门卫的水——无糖。他记得低处的人的禁忌。低处的人记他的好。好记性好的人，路宽；路宽的人，也被路宽的人护着。这条是武器还是路，看他怎么用。”"
    "方远的简报回了一条，破例带了判断。"
    voice "voice/ch9/ch9_0427_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这条我也记了。他的好记性不长在坏地方。"
    "这是方远第一次在简报里写判断，为了陈朗。两分钟后他出来，手里多了一杯奶茶。杯子上印着店名：三分甜。陈朗买的是五分——杯壁上贴着手写的一小行：给新来的。店员小妹追出来喊了一嗓子。"
    "店员：陈朗！你朋友上回那杯还没付！"
    voice "voice/ch9/ch9_0428_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "记我账上！"
    "店员：你上月还欠一包吸管！"
    voice "voice/ch9/ch9_0429_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "一起记！我有钱了全还！"
    "我站在小卖部门口，把这段全听见了。这个人的账，比方远的编号还乱。"
    voice "voice/ch9/ch9_0430_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "正好碰到你，给你带的。三分糖——你不是嫌甜吗，这杯五分。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你请我？"
    voice "voice/ch9/ch9_0432_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "训练补贴多出来了！就是补贴。"
    $ vn3_focus("linmo")  # [vn3-cg] cg05 期间不登台、不出名牌
    $ vn3_show_cg("cg05")  # [vn3-cg] cg05
    $ persistent.vn3_cg.add("cg05")  # [vn3-cg] cg05
    "窗口前风不大，杯壁是热的，我捏着吸管没戳。他小指勾着杯套边，隔着窗沿把杯递过来，我接的时候没敢碰他的手。"
    voice "voice/ch9/ch9_0433_chenlang.ogg"  # [vn3-wire]
    chenlang "喝啊，凉了不好喝。"
    "他笑得很亮，尾巴摇得像小满站在对面，我戳开了吸管。奶茶是热的，三个字的承诺里没有一个“真”字，全是真话。"
    $ vn3_hide_cg("cg05")  # [vn3-cg] cg05
    voice "voice/ch9/ch9_0434_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "三分糖那句是我猜的。你上次把食堂的糖包推给了宋辞。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你观察这个？"
    voice "voice/ch9/ch9_0436_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑八圈很无聊的，总得看点啥。"
    "他顿了顿，语气没变，话却换了方向。"
    voice "voice/ch9/ch9_0437_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你哥呢？怎么从来不见你提家里人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在外面，平时很少联系。"
    voice "voice/ch9/ch9_0439_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哦。"
    "收拾水壶的时候，老教练从场边走过来，站了站。"
    "老教练：你今天，心不在跑道上。"
    voice "voice/ch9/ch9_0440_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "在的在的！我圈数都数着呢！"
    "老教练：圈数在，魂不在。第三圈的第八步，你回头看了行政楼两次。"
    "陈朗的尾巴停了半拍。"
    voice "voice/ch9/ch9_0441_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……我看风向。"
    "老教练：风向朝东，你看西。"
    "他没再追问，背着手走了，走出去五步，又回头补了半句。"
    "老教练：孩子，跑道上躲不了事。跑道上只有你自己。"
    "陈朗站在原地，把这句话嚼了很久。他没追问，转而讲起小满学狼叫、把邻居家狗吓哭的笑话，讲到一半自己先笑场。笑完，他忽然问了自己一句没头没脑的话。"
    voice "voice/ch9/ch9_0442_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满问我，哥，你有没有做过亏心事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么答？"
    voice "voice/ch9/ch9_0444_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我说有。幼儿园偷拿过你的橡皮没还。我这些年最大的污点。最大。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那算什么亏心事。"
    voice "voice/ch9/ch9_0446_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "对小孩来说算！她的橡皮是小熊的！我很长时间睡不着！"
    "他说得严肃极了。一个能把幼儿园的橡皮记十年的人，能藏住多大的事——我的右栏添了一行：藏事能力，存疑。"
    voice "voice/ch9/ch9_0447_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她对着人家狗窝嗷一嗓子——真学狼！把邻居的狗吓得三天不敢出院。我爸说，我妹这是叫花名册！"
    "我喝完了奶茶，甜的，我记住了那个订书针眼。陈朗把三块五压在了杯子底下；他说请客，钱倒是自己付了——他请客，不欠账。走到教学楼，陈朗忽然回头喊：阿默——没事，就叫着顺口！"
    "我站在原地，这是这所学校里第一次有人这么叫我。走出操场前他回头看了一眼：陈朗又开始了下一组圈，影子被路灯拉得很长。晚上我在记事本上写下“阿默”两个字，又划掉，划痕很轻。睡前我把怀表擦了一遍，上弦八圈半——哥哥教的：表要养，人要等。"
    "然后我把今天的观察搬进右栏，宋辞教的格式，他第一次用得顺手。"
    "“15:02，训练真实，教练哨两次。15:07进后门。15:09出。手里：一杯奶茶。鞠躬一次。”"
    "最后一条我看了很久。鞠躬，他对校长鞠躬，对给他钱的人鞠躬——是礼貌，还是练习过的礼貌？右栏空着，我没答案。"
    "睡前，方远的消息来了。"
    voice "voice/ch9/ch9_0448_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "周二记录对上了。补充一条——你出来的时候，行政楼二楼灯亮了。二楼是财务室。"
    "我盯着“财务室”三个字。财务室跟勤工俭学，跟八万，跟奶茶钱——我没往下想。右栏又添一行：二楼灯亮，财务室。夜里陈朗的消息进来，只有一行。"
    voice "voice/ch9/ch9_0449_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，今天的奶茶好喝吗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "好喝，五分糖正合适。"
    "对面回了一串笑脸，七个，从呲牙到捂脸。我看着那串笑脸：这个人白天在给校长跑腿，晚上在给同学发笑脸——两张脸都是真的，拼在一起才是他。他回了两个字：睡了。对面又发来一个呲牙，然后安静了。"
    "我把手机扣下的时候，忽然想起白天那杯奶茶的五分糖：甜的东西，陈朗都记得给别人。"
    menu:
        "喝完不追问":
            $ item_milk_tea = 1
        "傍晚折回后门看交接":
            $ know_chen_envelope = 1
        "第二天当面质问":
            $ know_chen_training = 1
        "告诉周叙奶茶的事":
            $ know_zhou_still = 1
    menu:
        "帮陈朗拎两桶水":
            $ rel_chen += 1
            "他跑完接过去：“阿默，你比体育组靠谱。”"
            jump ch10
        "陪周叙清点运动会器材":
            $ rel_zhou += 1
            "他念清单我勾格子，配合得像排练过。"
            jump ch10
        "帮宋辞把图书馆的书还了":
            $ rel_song += 1
            "他第二天塞给我一枚书签，纸是稿纸裁的。"
            jump ch10
        "给方远带一盒夜宵":
            $ rel_fang += 1
            "他盯着盒子看了两秒：“……谢了。”尾音几乎听不见。"
            jump ch10

label sc_1967af06_CH10______:
    label ch10:  # 📍 标记点
        $ vn3_unlock_chapter("ch10")  # [vn3-progress] 章节解锁 ch10
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    "宋辞的笔记本周日晚被盗。周一下午，我去看过他宿舍的窗：窗在一层，窗外是花坛，花坛的土是翻过的，有人踩过；插销完好，锁芯侧面有三道新划痕，技术性开锁，不是熟人顺手拿的。"
    "我蹲在窗台边看了很久。哥哥教过我看划痕：起钻的位置、走钻的方向、收钻的深度。三道划痕起钻都在左下，走钻向右——右撇子用左手持工具，或者，左撇子用右手。跟谁的手对得上，我没往下想，先把三道划痕的方向记了下来：左深右浅。撬锁的人带着工具来，工具是有来历的。"
    "窗下花坛的土翻了半掌宽，鞋印只有前掌——蹲着作业的人，蹲得住，手法稳。哥哥教过我看现场：慌的人会看四周，稳的人只看手里；窗台上的脚印一次到位，没有第二个。窗台内侧落着一小截黑色绒羽，我捏起来对着光看——乌鸦的绒羽。我认识一只乌鸦，可方远为什么要来宋辞的窗下？也可能不是他的，换毛季，全校的窗台上都有毛。我把那截绒羽收进纸包，编号进记事本：第三包。"
    "周一早上，论坛挂出截图：那行“三天后，体育馆，有人晕倒”，配字“预言？还是自导自演？”，发帖时间周日23:47。帖子被删的第二天，陈朗用粉笔在黑板角落写了“我信宋辞”，值日生擦了，他又写，写了三次；第三次值日生没擦，第四次，黑板上多了一行不是陈朗笔迹的小字，跟着他的那行后面：+1。传染开始了。"
    "第三节课后，帖子和跟帖一起消失了，陈朗刷新了五次。"
    voice "voice/ch10/ch10_0451_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "谁删的？"
    "我做选择前的最后一眼，先看了行政楼的灯——灭了；看了方远的羽毛——立着；看了自己的怀表——秒针在走。三样东西都看了，我才开口。开口之前的半秒，我咽了一次口水；方远看见了，没说。有的人开口前咽口水，是学别人的——学谁，方远没问。"
    voice "voice/ch10/ch10_0452_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我让技术部撤的。谣言止于删除。"
    "宋辞低着头没说话。方远把手机屏幕转向我——撤帖之前，他截了三个版本，文件名编号：013。方远把音量压到只有两个人能听见。"
    voice "voice/ch10/ch10_0453_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "删帖用的技术部账号。技术部只有两个人。另一个是我。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那删帖的是——"
    voice "voice/ch10/ch10_0455_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你猜。猜完先别说。"
    voice "voice/ch10/ch10_0456_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "IP是动态的。可动态IP也要拨号。谁拨的号，机房有账。账我明天去对。"
    "他把打印出来的名单第一页推给我。"
    voice "voice/ch10/ch10_0457_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "看域名。注册邮箱，百分之八十七是学校邮箱。百分之十三是公共邮箱。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "校内的人发的。"
    voice "voice/ch10/ch10_0459_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "校内的人，或者，拿得到校内名单的人。"
    "他把那一页收回去，折了右上角——查完的。"
    voice "voice/ch10/ch10_0460_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这条线索走完一段了。下一站，拨号记录。"
    "他说“下一站”的时候，语气像报公交报站。跟帖盖到四百层，教导处广播播了三遍“不信谣不传谣”，还是有家长打电话到校办；家长群里有人@班主任，要求“处理预言学生”。跟帖翻到一百多层的时候，混进来一条不一样的。"
    "“别查了。再查下一个轮到你们。”发帖时间只存在了四十秒，就被管理员删了，方远截到了，文件名：014。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这条跟“预言”帖不一样。"
    voice "voice/ch10/ch10_0462_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "预言帖是带节奏的。这条是吓人的。带节奏的想要热闹，吓人的想要你停。"
    "他顿了顿。"
    voice "voice/ch10/ch10_0463_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "想要我们停的人，跟想让我们以为有内鬼的人，不一定是同一拨。"
    "宋辞被教导处约谈了二十分钟。回来后，他把谈话内容写在稿纸上，落款时间精确到分。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "约谈说什么？"
    voice "voice/ch10/ch10_0465_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "问我小说灵感哪来的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么答的？"
    voice "voice/ch10/ch10_0467_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "观察。"
    "他把“观察”两个字也写进了稿纸，又补了一行：他们想知道我看没看见。我说，没看见。那张稿纸折成四折，进了贴身的口袋。"
    voice "voice/ch10/ch10_0468_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这个放身上。抽屉会被撬。"
    "约谈是有记录的。班主任把记录的复印件给了宋辞一份——学校流程要求双人在场、双方签字。宋辞翻到落款，看了很久。"
    voice "voice/ch10/ch10_0469_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这次约谈，签字栏只有一个名字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁签的？"
    voice "voice/ch10/ch10_0471_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "教导主任。另一个“在场”的人，签名栏是空的。"
    "我把复印件也折了四折，跟谈话记录放在一起，纸包越来越厚。陈朗第一个站到我桌前。"
    voice "voice/ch10/ch10_0472_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我相信宋辞。我相信他。"
    "宋辞按着胃，始终没抬头。"
    voice "voice/ch10/ch10_0473_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "偷本子做什么。抄走做什么。"
    "他的耳朵罩得更低了，整节课一个字没写，稿纸一张都没碰。第二节自习课，我的余光一直挂在宋辞身上：宋辞在写字，写三行，停一下，笔尖顿三次。第一次顿，是写到“本子”两个字；第二次顿，是写到“偷”；第三次顿，是写到“谁”。顿完他把这三个词各描了一遍，描完继续写，没再顿过。我看懂了——他在给自己上药，写一遍是疼，描一遍是让它结痂。"
    "方远课间把我叫到楼梯间，开门见山。"
    voice "voice/ch10/ch10_0474_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "发帖的IP，我拿到了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在哪儿拿到的？"
    "方远看了我两秒，把手机收了回去。"
    voice "voice/ch10/ch10_0476_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……还没核实。你们随意。"
    "他走的时候羽毛是塌的。回机房前，他把手机里那页截图存了档——我瞥见文件名，是一个编号：012。下午方远把IP的追踪结果给了我，交出来的其实是一条路径。"
    voice "voice/ch10/ch10_0477_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "发帖账号注册于论坛清退旧用户的那一天。那天有一批老账号批量注销。名单我有一份。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以发帖的人手里有名单？"
    "那条恐吓帖的余波，第二天就有了回音。公示栏上，宋辞贴的谈话记录外罩了一个玻璃框——教导主任让人加的。玻璃框，把反制变成了展示。宋辞看完玻璃框，在本子上写了一行：他们不拆，他们展览。展览比拆高级——拆是怕，展览是“我不怕你看”。"
    "方远的014存档边上也添了一行。"
    voice "voice/ch10/ch10_0479_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "旧账号名单，来源是论坛管理后台的备份，2019到2023。有这份备份的人，两只手数得过来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你是两只手之一？"
    voice "voice/ch10/ch10_0481_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我是一只手。另一只是谁——查到再说。"
    voice "voice/ch10/ch10_0482_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "有名单的人不多。教务处、档案室、学生会。"
    "他把名单的来历说了一半就停了。剩下的一半，写在了014那条恐吓帖的存档边上——“他们不怕被查。他们怕有人看。”"
    "晚上我去还书，看见宋辞把剩下的稿纸锁进抽屉，钥匙塞进药瓶的棉花底下，然后他把药瓶放进书包，书包背走了。"
    voice "voice/ch10/ch10_0483_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别学我藏东西。会忘。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你会忘事？"
    voice "voice/ch10/ch10_0485_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我胃疼起来，什么都想不起来。所以重要的东西，我放在纸上。"
    "他把新写的那页谈话记录递给我看。落款下面，多抄了一行小字：摘录自教导处工作手册第41页——“谈话需双人在场，记录需双方签字”。"
    voice "voice/ch10/ch10_0486_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这次约谈，只有一个人。手册上没有这个流程。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以——"
    voice "voice/ch10/ch10_0488_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "所以我没有“被谈话”。我是被看了一眼。"
    "第二天早读，他做了一件让全班安静的事：把那份谈话记录的复印件举起来，当着全班念了落款。宋辞把“玻璃框”三个字圈了。"
    voice "voice/ch10/ch10_0489_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "圈是提醒自己——不要表演。表演会让纸失真。纸一失真，我前面记的全白记。"
    voice "voice/ch10/ch10_0490_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "十一月四日，教导处约谈。在场二人，签字一人。"
    "念完他把纸贴在了教室后面的公示栏上，贴正，压平。"
    voice "voice/ch10/ch10_0491_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "纸会说话。它说漏了一个字。"
    "班主任从后门进来，看了一眼公示栏，没揭，走的时候在门口站了两秒。临走，周叙过来了，手里拿着一把新锁。"
    voice "voice/ch10/ch10_0492_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "宿舍的锁芯旧了，我批了新的。明天换。你的稿子要是怕丢，先挪我那儿放几天——学生会保险柜。"
    "宋辞看着他，看了两秒才开口。"
    voice "voice/ch10/ch10_0493_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "谢谢。不用。纸跟人分开，才安全。"
    "两个人交完手，各退半步，周叙把新锁留在桌上。第二天他去了人事处窗口，假装问勤工俭学的事；窗口的架子上摆着一摞册子，临时工登记册的封面是新的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "师傅，去年的临时工册子能借看看吗？我打个样。"
    "窗口里的人翻了两下。去年册子？旧的那本——丢了。丢了两个字说得平常。册子会丢，纸会丢，丢的方式都是“没有恶意”的方式。"
    voice "voice/ch10/ch10_0495_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "锁留给你。装不装，你定。"
    voice "voice/ch10/ch10_0496_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "定。不装。"
    voice "voice/ch10/ch10_0497_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……为什么？"
    voice "voice/ch10/ch10_0498_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "装了新锁，撬锁的人会换更贵的工具。我不想让他的工具升级。"
    "周叙看了我两秒，把锁收回兜里。"
    voice "voice/ch10/ch10_0499_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……你这人，不好对付。"
    voice "voice/ch10/ch10_0500_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "好对付的人都先出事了。"
    "这句话落在屋里，没人接，它是这段时间唯一一句全对的话。"
    voice "voice/ch10/ch10_0501_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……也对。"
    "他把新锁放下，走了，走到门口又回头。"
    voice "voice/ch10/ch10_0502_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "锁是我批的。谁配了备用钥匙，登记表上有。你要看，我给你看。"
    voice "voice/ch10/ch10_0503_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "现在就要看。"
    "周叙把登记表拿来了，一行一行，没有宋辞宿舍的号。宋辞看完，说了声谢。两个人之间刚才那两秒的对视，我没看懂，但记下来了。"
    menu:
        "当众替宋辞说话":
            $ flag_song_backed = 1
            jump ch11
        "陪着方远核实IP":
            $ know_ip_office = 1
            jump ch11
        "让方远先别声张":
            $ flag_fang_hides_ip = 1
            jump ch11
        "去问周叙的意思":
            $ know_zhou_defend = 1
            jump ch11

label sc_17ddabef_CH11______:
    label ch11:  # 📍 标记点
        $ vn3_unlock_chapter("ch11")  # [vn3-progress] 章节解锁 ch11
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg guard_booth_night")  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    "晚自习第二节，宋辞突然给我传了张字条。"
    "“第三章那本速写，你锁的时候，柜门边上有个指印。看一眼，擦掉。”"
    "我把柜门凑到灯下，指印很淡，像有人隔着手套摸过；我用袖口把指印擦了，擦完柜门还是那个柜门。擦完我又多看了一眼柜缝——柜门合上后，缝里的灰有一道新的断口：有人开过柜，没开成，或者开了一半，被什么打断了。我没声张，把这一条进了右栏。"
    "晚自习后，我回教室取落下的记事本。走廊的灯只亮了一半，声控灯要跺脚才亮，我没跺脚。脚步声在背后跟了三层楼，不紧不慢，鞋底压着水泥缝的节奏；我停，那脚步也停。"
    "哥哥教的第二招：走在前面的人可以说话，说给空气听，后面的尾巴听不听得懂是他的事。我在心里过了一遍排除法：三种人跟人——老师，步子匀，不躲反光；保安，贴墙根，会主动现身；外人，鞋跟重，落地散。背后这位步子匀，贴柱子，不现身，三个条件拼出一个不像三种人的人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "对着空气自言自语：记事本落在教室了，回去拿了就睡。脚步声没变，跟梢的人不听内容，听节奏。"
    "我在二楼拐角蹲下去，假装系鞋带。玻璃窗的反光里，身后那道影子退进了柱子后头；影子在柱子后停了三拍，我系鞋带也系了三拍。哥哥以前带我夜跑时教过：反光不会说谎，回头才会。"
    "拐角处驼背保安从器材室方向出来，往我身侧一站，脚步声退了，没了。可器材室的灯没开，那个人不是从器材室来的，来的方向是行政楼。保安递来一张纸条，转身就走，外八字，手套，左手抬起来的时候小指僵着。纸条折了四折，我接过来的时候，雨正打在玻璃上。"
    $ vn3_focus("linmo")  # [vn3-cg] cg06 期间不登台、不出名牌
    $ vn3_show_cg("cg06")  # [vn3-cg] cg06
    $ persistent.vn3_cg.add("cg06")  # [vn3-cg] cg06
    "岗亭的灯是暖黄的，玻璃上全是雨痕，还有半个按上去的手印。"
    "纸条从我手里过了一遍，四折的边角被雨气泡得发软。"
    $ vn3_hide_cg("cg06")  # [vn3-cg] cg06
    "纸条上一行字：小心身边人。左手写的字，横画上挑，笔画很硬，像刻上去的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "追上去：你是哪个班的？——对方摆摆手。你叫什么？——帽檐底下没有声音。"
    "我把纸条凑到灯下又看了一遍：钢笔字，笔尖有一道豁口，每个字的横画末端都带一个极小的毛刺——写的人用的那支笔，笔尖磕过。五个字的字距也是账：“小心”和“身边人”之间空了半格，写的人在两个字之间停过笔，停笔的地方往往是要紧的地方。我认得那道豁口。哥哥有一支老钢笔，笔尖磕过一次，是小时候俩人抢笔摔的。我把这个念头按了回去，按得很用力，像按一枚图钉——世界上豁口的钢笔多的是。"
    "保安亭的灯下，排班表压在玻璃板底下。我扫了一眼，没能记住几行字，就被值班的目光送走了。玻璃板底下压着的旧排班表换过一张，新的一张边角露出一角日期：11月；旧的那张，没人知道去了哪儿。亭子里值班的是个老保安，姓王，帽檐压得低。"
    "王师傅：你天天在门口转什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看排班。"
    "王师傅：排班有什么好看的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看谁少了。"
    "王师傅：少了也不归你管。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "归谁管？"
    "王师傅：归填表的人管。"
    "他说完从抽屉里摸出一个橘子，隔着窗递出来。"
    "王师傅：拿着。别天天白站。"
    "橘子是凉的，皮上有一层薄霜。我接了，没当场剥，揣进兜里；第二天他把橘子皮晒在窗台上，晒干了自己收走。我站在亭子外数出口，数到第二个时，驼背保安从亭里出来，把手电塞给我。"
    "接下来的三天，我每天傍晚都绕到保安亭，不说话，只记录。"
    "“周二17:55换班，白班两人，夜班一人。”"
    "“周三18:10夜班出发，巡逻四十分钟，走教学楼与实验楼。”"
    "“周四18:08出发。走的路线不一样——多绕了行政楼。”"
    "排班表上夜班一人，巡逻四十分钟，可我自己掐过，夜班回来时离出发超过一小时。多出来的二十分钟，巡逻路线是影子路线，没有写在任何一张表上；影子路线加学生会的巡逻路线，盖住了全校，只有一块地方两条路线都没盖到：地下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这是——"
    "保安没说话，往教学楼的方向抬了抬下巴，意思很清楚：路黑。"
    "我握着那支手电走完半条路。手电是旧的，开关磨得发白，手电筒身上贴着一小截胶布，胶布的缠法一圈压一圈，留活头。我盯着那截胶布看了很久：医疗绷带的缠法，哥哥学过急救，全校教过急救的人，他认识一个。我又把这个念头按了回去，按得很用力，像按一枚图钉。"
    "第二天我把手电放回保安亭窗台，手电下面压了一张纸条：谢谢。傍晚再看，纸条没了，窗台上压着一张新的，只有两个字。不谢。"
    "保安的字，左手，上挑；两个字写完，笔锋收得很稳，不是随手回的，是认真写的。“不谢”那张字条我没扔，把两张纸条并排夹在记事本里——左边“小心身边人”，右边“不谢”。一张是提醒，一张是回应，同一个人的两面：一个把你往外推，一个把你往回接。看完合上，我把记事本往怀里挪了挪。我捏着那张“不谢”，站在窗台前笑了一下，我自己都没察觉。窗台上还多了一瓶新的洗手液，松木皂味的，味道又近了一步。"
    "第四天傍晚，保安亭的灯没亮。换班的钟点过了，人没来，我在亭外站了十分钟才走。我开始在意这个人的缺勤——在意，就是关系的开始，我知道自己又往里走了一步。"
    "第二天中午，陈朗端着两份饭在操场边找他。"
    voice "voice/ch11/ch11_0510_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你这几天都往保安亭跑。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看排班。"
    voice "voice/ch11/ch11_0512_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "排班我也看。我看了三年，只看出谁总迟到。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看出谁了吗？"
    voice "voice/ch11/ch11_0514_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "看出我自己。"
    "他把饭盒塞过来，饭盒底下垫着一张纸巾。"
    voice "voice/ch11/ch11_0515_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你是不是在找人？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "找排班。"
    voice "voice/ch11/ch11_0517_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "排班不是人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "排班后面是人。"
    "陈朗想了想，把筷子插进饭里。"
    voice "voice/ch11/ch11_0519_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你找到了叫我。我跑得快。"
    "下午在图书馆，宋辞把一本书推过来，推的时候没抬头。"
    voice "voice/ch11/ch11_0520_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你右手兜里那张纸，边角已经磨毛了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道在右手兜。"
    voice "voice/ch11/ch11_0522_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你走路的时候右手不摆。不摆的那只手，在护东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "护一张纸。"
    voice "voice/ch11/ch11_0524_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "护一句话。"
    "他把书翻到中间，压了一张便签，便签上写着：纸怕水，油，人。"
    voice "voice/ch11/ch11_0525_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这三样，你最近都碰过。"
    "第二天他把纸条拿给周叙。周叙看了很久，看的时间比字数长。"
    voice "voice/ch11/ch11_0526_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "可能是哪个老师。名单我帮你查。"
    "次日中午周叙把纸条还了回来，双手递的，折痕比原来多两道。影子路线我画进了记事本，画到地下入口那一块，笔停了。两条路线之间有一块双方都不去的空地，空地的形状接近一个圆；圆心在旧校舍的地下，两条路线绕开同一个圆心，巧合画不出两个圆弧。"
    "夜里我把保安纸条和哥哥的贺卡叠在一起，对着台灯照。两张纸对着光，纤维的走向一致：同一家纸厂，同一批纸。纸对上了，我放下纸，在右栏写了一行，又划掉。划掉的那行是：保安是哥。划掉之后，写了新的一行：纸同批。人不认。我把这一页折了左上角，画完影子路线，关了台灯。"
    "以前的本子放在桌上，谁看都行；现在有一页不能给任何人看，包括同伴。我把本子塞到枕头底下，枕了一夜，脖子有点酸；其中一道折痕压过了字的笔画——展平过，又折起，被反复读过。"
    voice "voice/ch11/ch11_0527_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "查到了。临时工，上周已经办完离职。你别怕，有我。"
    "他说“别怕”的时候很轻，像怕惊着什么。周叙还附了一张名单复印件——保安排班表。我扫了一眼，“李成”的名字在列，墨色比别的名字深；深了不止一度，是后来添上去的，补登的名字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这个李成，什么时候入职的？"
    voice "voice/ch11/ch11_0529_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "八月末。跟你差不多。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁批他进来的？"
    voice "voice/ch11/ch11_0531_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "人事处。手续齐全。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "手续齐全。"
    "周叙看了我一眼。"
    voice "voice/ch11/ch11_0533_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你重复了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你说过很多次“手续齐全”。档案室、报修、门禁、人事——每一次都齐全。"
    "周叙端着水杯的手没动。"
    voice "voice/ch11/ch11_0535_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……手续齐全的学校，出事的时候就不怪手续。"
    "这句话没头没尾，他放下杯子走了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "跟我差不多。"
    "我记得八月末。哥哥的短信停在1月7日，八月末我还没转学，那这个“李成”是先我一步进来的。我把纸条夹回记事本，折痕硌手。"
    "当晚我翻出哥哥的旧短信，最后一条停在1月7日21:33：最后信号，学校西南三公里。短信只有一行，再往前翻，是两年前的：阿默，降温，加衣。抽屉最底下有一沓贺卡，每年一张；我抽出最近那张——横画上挑，笔画很硬。我把贺卡放回去，压好。贺卡旁边压着一张旧明信片，边角磨圆了。十个月，零一天。"
    "压贺卡的时候，抽屉最底下又露出一样东西——高中错题集，扉页写着“林渊”，名字写得很重。我翻开中间，一张警校训练营的合照滑出来：一排人站在靶场前，哥哥站最边上，笑得没心没肺，照片背面写着一行字：毕业前最后一个冬天。照片上的哥哥，跟保安亭里那个驼背外八字、帽檐压得很低的保安，是同一个人吗。我把合照夹回错题集，压好。"
    "——林默的记事本：11月8日。纸条，“小心身边人”，左手字，上挑，钢笔豁口——哥哥的笔也有豁口（按回去了）。保安，小指僵，从行政楼方向来。手电，谢谢纸条，换来“不谢”——两个字，左手字，认真写的。洗手液，松木皂——味道更近了。排班表：李成，八月末入职，墨色深——补登。跟我转学前后脚。"
    "（同页，隔两行）11月9日，周叙把纸条还了，折痕压过笔画——被反复读过。贺卡字迹，上挑，和纸条一样。离职——谁批的？十个月零两天。"
    menu:
        "让周叙把名单给你看":
            $ item_note_back = 1
            jump ch12
        "自己去抄保安排班表":
            $ know_guard_name_li = 1
            jump ch12
        "再翻一遍哥哥的旧物":
            $ know_brother_signal = 1
            jump ch12
        "告诉方远纸条的事":
            $ flag_fang_guard_note = 1
            jump ch12

label sc_298fcf54_CH12____:
    label ch12:  # 📍 标记点
        $ vn3_unlock_chapter("ch12")  # [vn3-progress] 章节解锁 ch12
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg playground_day")  # [vn3-wire]
        $ vn3_bgm("day")  # [vn3-wire] bgm:day
    "运动会，广播在放进行曲，看台上铺着报纸，风一吹全是浮毛。升旗，全校肃立，国旗升到顶，风把旗角抽得啪啪响。我站在队列里，左边的味道是陈朗的沐浴露，右边的味道是宋辞的药，后排是不知道谁的泡面味。一千米内，几百种味道挤在一起，狼的群性在这种时刻会醒——我会不由自主地想记下每一种味道；记下来，就等于承认这些人跟自己有关。我来这学校两个月，第一次承认。"
    "运动会前夜，周叙把四个人的装备挨个查完，陈朗那份查得最细，跑鞋鞋带头都打了结。查到宋辞那份，多出来两样——一把折叠椅，一个暖水袋。"
    voice "voice/ch12/ch12_0537_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我坐看台，不用站？"
    voice "voice/ch12/ch12_0538_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你坐看台，别站。站久胃往下坠。"
    "宋辞把暖水袋拿在手里掂了掂，又放了回去。"
    voice "voice/ch12/ch12_0539_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……热水我去接。袋子留下了。"
    voice "voice/ch12/ch12_0540_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "行。"
    "两个人交接东西，谁都不说谢，谁都没漏。粘毛滚筒的摊子在校门口支了三个，两块钱滚一次，生意火爆；陈朗滚了三次，滚完理直气壮。"
    voice "voice/ch12/ch12_0541_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不是爱干净。我是怕毛粘在号码布上，风阻变大！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "连风阻你都算进去了？"
    voice "voice/ch12/ch12_0543_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "零点零几秒也是秒！"
    voice "voice/ch12/ch12_0544_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大，你这是检查还是伺候？"
    voice "voice/ch12/ch12_0545_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "检查。伺候要收费。"
    "开幕式，广播念班级。念到高二（3）的时候，念名单的广播员顿了一下——"
    "“高二（3），应到四十一人，实到四十人。”"
    "广播员念完高二（3）的名单，顿了顿，补了一句官方的话。"
    "广播员：祝各班取得佳绩。"
    "一句话把空白盖住了，盖得严丝合缝——官方话语最擅长的就是这个。那一秒的停顿，比任何一段广播词都长。看台上安静了一拍，又恢复了；生活的刺就扎在这种地方，扎得很浅，看不见血。陈朗站在队伍里，手里攥着接力棒。他不认识许闻，但他是体育生，他懂“缺一人”是什么意思——缺的那个人，曾经也在某个起点线上跺过脚。"
    "我在看台边上看见了许闻的母亲。她站在铁丝网外，运动会人多了，她挤不进来，就贴着网看；板子今天没带，手里抱着一件叠好的外套，像是给谁带的。陈朗也看见了，他没说话，把自己的折叠椅搬了出去，从铁丝网的缝里递到她手边。许母愣了一下，接了；她说了句什么，隔着人群，我只看见她的嘴动了动，然后笑了一下。坐下之前，她从布袋里掏出一颗糖，隔着铁丝网塞给陈朗，橘子糖，最便宜的那种。陈朗没吃，跑回看台揣进了兜里；散场后他掏出来看了一眼糖纸，普通的橘子糖，两毛钱一颗。他没吃，把糖夹进了训练日志，跟奖状放在一起。三周来，我第一次看见她笑。"
    "那把折叠椅留在了铁丝网边，椅子腿上缠着一根头发——许母的。陈朗没摘，椅子他没还，头发也缠在上面。"
    "陈朗回来坐下，尾巴在长凳上拍了拍。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "她说了什么？"
    voice "voice/ch12/ch12_0547_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她说，谢谢，孩子。"
    "运动会散场，五个人在食堂凑了一桌庆功面，打菜的阿姨给每碗面多加了一勺卤。"
    "阿姨：拿了名次的都有。广播我听了，全校都在听广播。"
    voice "voice/ch12/ch12_0548_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "阿姨，我们没拿名次的呢？"
    "阿姨：没拿名次的也加。你跑得辛苦。"
    "她那一勺，一视同仁。陈朗说完这句，半天没再说话，过了很久，他摸了摸鼻子。"
    voice "voice/ch12/ch12_0549_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她笑的时候，跟许闻一模一样。一模一样。"
    "4×400最后一棒，第四棒交接出了险情——棒差点脱手，陈朗扑救时整个人摔在跑道边，手先撑了地。他爬起来把棒拍给周叙，拍完才龇牙。"
    voice "voice/ch12/ch12_0550_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大你行不行啊！"
    "第二棒交接完，宋辞从看台上下来，把一瓶水塞给了跑完的陈朗。水是宋辞药瓶里的水——他先把药片倒出来攥在手心，才把瓶子递过去。"
    voice "voice/ch12/ch12_0551_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你的药水！"
    voice "voice/ch12/ch12_0552_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "瓶子是干净的。药在我手里，我等会干吞。"
    voice "voice/ch12/ch12_0553_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "干吞会卡！会卡！"
    voice "voice/ch12/ch12_0554_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就当我卡过一次。你先喝。"
    "陈朗捏着那瓶水，喝了半瓶，剩下半瓶塞回给宋辞。"
    voice "voice/ch12/ch12_0555_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "兑点水，当糖浆。药不能干吞！"
    voice "voice/ch12/ch12_0556_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "交给我。"
    "他跑赢了两个人，呼吸从第一圈到最后一圈都是匀的。方远在场边拍了一段视频，回放时逐帧看了一遍。"
    voice "voice/ch12/ch12_0557_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "摆臂贴身，前掌落地，呼吸四步一循环。跑步都像做报表。"
    voice "voice/ch12/ch12_0558_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "报表式跑步能赢吗？"
    voice "voice/ch12/ch12_0559_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "赢了。"
    "散场后，宋辞把那个“北”字箭头的事主动摊开了。"
    voice "voice/ch12/ch12_0560_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你看到我画的箭头了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看到了。指向旧校舍。"
    voice "voice/ch12/ch12_0562_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我没有指向那里。手自己画的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "无意识的笔迹。"
    voice "voice/ch12/ch12_0564_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯。无意识的才是真的。我的意识已经会说谎了，手还不会。"
    "他说完把那一页折了左上角。"
    voice "voice/ch12/ch12_0565_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……那我也要学报表！"
    voice "voice/ch12/ch12_0566_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你学不来。你的报表里全是心率。"
    "冲线之后周叙晃了一下，扶住了栏杆，右手手指隔着袖口按了按左腕，围巾还系在脖子上。广播里念着成绩，围观的起哄让会长摘围巾降温，他抬起手挡了挡——用挡阳光的姿势，挡了阳光，没挡围巾。"
    voice "voice/ch12/ch12_0567_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "一瘸一拐冲过去：老大你捂着这个跑的四百米？！"
    "傍晚的跑道上人散得差不多了，他伸手去扯围巾。鞋被踩掉了一只，他没穿号码布，只套了件马甲，单脚光着站在跑道上。医务室的事之后，我问过他一次。"
    $ vn3_focus("linmo")  # [vn3-cg] cg07 期间不登台、不出名牌
    $ vn3_show_cg("cg07")  # [vn3-cg] cg07
    $ persistent.vn3_cg.add("cg07")  # [vn3-cg] cg07
    "围巾两头各在一只手里。陈朗攥着流苏那头，周叙按着贴颈的一头，谁都没先松。"
    "跑道上的风把围巾边角抽得直晃，看台上的空座一排排暗下去。"
    $ vn3_hide_cg("cg07")  # [vn3-cg] cg07
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你长期吃什么药？"
    voice "voice/ch12/ch12_0569_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "维生素。真的，维生素。"
    "他从书包里摸出一个小瓶——B族，白色的瓶身，标签齐全。我看着那个瓶子：瓶子是真的，习惯是真的，但“只吃维生素”这件事，他给不出证据。我没有追问，右栏添一行：药单划掉“复方”，瓶子齐全，可信度待定。"
    voice "voice/ch12/ch12_0570_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "猛地推开他：别动！"
    "声音不大，整个交接区都听见了。陈朗的手停在半空，尾巴一下子夹住了。"
    "周叙缓了两秒，声音放回来。"
    voice "voice/ch12/ch12_0571_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "脖子有疤。烫的，丑。别让人看。"
    voice "voice/ch12/ch12_0572_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "疤、疤有什么……我给你买遮疤贴！我明天就去买！"
    "遮疤贴他早就买了，藏在铁皮铅笔盒里，昨天刚在自己的膝盖上试过粘性。场面就这么散了，下午接力队拿了第二。广播念到接力第二，奖状发到手里，陈朗举着看了半天；这回他没折飞机，把奖状压平，夹进了训练日志，这次留着。老教练赛后也总结了一句。"
    "老教练：接力第二，够吹一学期。别吹一年——吹一年，明年就该输了。"
    "陈朗把这句话也记进了训练日志，跟奖状、橘子糖放在一起。他的本子越来越像杂物盒，塞的都是别人给的。合影时摄影师喊“会长笑一个”，周叙笑了，围巾上方的笑，标准得像课本；合影时周叙站在最边上，围巾掖进衣领。"
    "医务室里，校医给周叙量了血压，开了一袋补液盐，在药单上写了“复方”两个字，写完自己划掉了。"
    "校医：写复杂了。就是补液盐，糖加盐。别多想。"
    voice "voice/ch12/ch12_0573_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不会多想。"
    "他把药单折起来，放进围巾内侧——跟U盘放一层；那一层里还有很多折痕，长期折痕。"
    "校医：偏低。你这底子，长跑别硬撑。天冷也少吹风。"
    voice "voice/ch12/ch12_0574_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "谢谢。我知道了。"
    "低血压，长年围巾，怕风。这些拼在一起，是一个底子虚的人把自己管理得很精密的样子。看台上，宋辞在本子末页添了一笔：按胃，第四十一次。风向，北。那个“北”字旁边，他画了个小箭头，箭头指向旧校舍的方向——他自己没注意。晚上十一点，我收到一条消息。"
    voice "voice/ch12/ch12_0575_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "今天凶了你朋友，抱歉。疤是小时候烫的，不太想让人看见。别告诉他我推了你。"
    "我盯着“凶”字看了很久。那个人推人的时候，指节是白的。回复框里他打了三行字，删掉两行，最后只发了一句。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "收到，我不会跟他提。"
    "我把短信截了屏，贴进记事本——纸上的事才作数，这个格式，我从宋辞那儿学的。散场时方远把运动会全程录进了机房硬盘，他说：数据比人记性好。宋辞回了一句：纸也是。"
    menu:
        "追问疤的范围":
            $ know_scarf_reject = 1
        "回消息说没事":
            $ know_zhou_night = 1
        "替他在群里圆场":
            $ flag_group_calm = 1
        "告诉陈朗以后别碰":
            $ know_chen_guilty = 1
    menu:
        "陪周叙去医务室拿冰袋":
            $ rel_zhou += 1
            "他隔着围巾说了句：“今天，谢谢。”"
            jump ch13
        "替陈朗写检讨":
            $ rel_chen += 1
            "他看完郑重宣布：“比我的训练日志还齐。真的，我拿去当字帖。”"
            jump ch13
        "给宋辞撑了一下午遮阳棚":
            $ rel_song += 1
            "他挪了挪椅子，往我这边靠了半格。"
            jump ch13
        "帮方远看一天机房":
            $ rel_fang += 1
            "他在我的本子上画了一只乌鸦，没署名。"
            jump ch13

label sc_330a6248_CH13___:
    label ch13:  # 📍 标记点
        $ vn3_unlock_chapter("ch13")  # [vn3-progress] 章节解锁 ch13
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    "方远把三张截图投在白板上之前，先做了件小事——按时间戳排好序，时间戳一律朝外。"
    voice "voice/ch13/ch13_0577_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "看数据，先看顺序。顺序乱了，结论就是编的。"
    "三张截图的来路，他也交代了。"
    voice "voice/ch13/ch13_0578_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "走廊监控走机房的备份流。我有权限看，没有权限删。这三张，原图都在，改一个像素，你们对着时间戳查。"
    "他停了一拍，把打印出来的特征表钉在墙上，钉子敲得很轻——这面墙已经贴满了，每一颗钉子都是他自己钉的。三张截图，他等了三天才召集。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么等三天？"
    voice "voice/ch13/ch13_0580_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我给他留了三天解释期。周一发的消息，问他15:07在不在。周二，没回。周三，他说“在忙”。"
    voice "voice/ch13/ch13_0581_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我给过他机会。三天，他只字未提。所以今天摊牌。"
    "他说“机会”两个字的时候，羽毛是平的，平得像他给自己划的线——线以内的，他给足；线以外的，一分不给。"
    "第一张：走廊监控，陈朗和贺明远擦肩，手递手，金属物反光。"
    voice "voice/ch13/ch13_0582_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "上周三，15:07。"
    "第二张，两人又擦了一次肩；第三张，画面角落里还有半个身影，时间戳差两分钟——周叙，站在监控的边缘上。"
    "五个人进活动室的方式各不相同。陈朗抱着钥匙进的——钥匙圈上挂着小满编的红绳结；宋辞最后进，进门先扫了一圈座位；周叙带着台历进的，当天那格写着“14:00 器材清点”。我看见了那行字：器材清点，不是这场会。是他没料到，还是他写得给谁看——右栏又添一条。"
    "开场前的走廊里，陈朗等着我，两个人一起往活动室走。"
    voice "voice/ch13/ch13_0583_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，问个事。开完会，咱们还能一起吃饭吗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "能，开完会一起去。"
    voice "voice/ch13/ch13_0585_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那就行。那就行。"
    "他问得很直，直得像在问明天天气；可这个问题本身就是答案——他在怕散伙。"
    voice "voice/ch13/ch13_0586_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他每一次都在。"
    "活动室安静得能听见风扇。进门的人各有姿势，陈朗是抱着钥匙冲进来的，进门第一句。"
    voice "voice/ch13/ch13_0587_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我先说！不是我！不是我！"
    voice "voice/ch13/ch13_0588_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "没人说是你。"
    voice "voice/ch13/ch13_0589_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你白说了！"
    voice "voice/ch13/ch13_0590_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……嗯。我白说了。"
    "屋里刚压下去的那股冷，被这一句顶回去了半格。方远的羽毛压了压——他不喜欢冷场被打断，但今天，被打断得正好。宋辞的铅笔尾敲了两下，像给这一幕记了个拍子。"
    "陈朗把钥匙放到了桌子中央。K-07，钥匙圈上还挂着器材室的标签，钥匙圈上还有一样东西——一小截红绳编的结，编得歪歪扭扭。"
    voice "voice/ch13/ch13_0591_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满编的。她说挂着不容易丢。从来没丢过！"
    "没人接钥匙。那把钥匙在桌子中央躺了一节课，谁都没碰，它比任何话都响。下课铃响，陈朗抓起钥匙就往外跑——去还钥匙。器材室的大爷接过去，掂了掂，放进抽屉。"
    "大爷：哦，那就再放回去吧。"
    "没有登记，谁都可以拿，拿了也没人知道。我多问了一句：大爷，这钥匙平时谁都能拿？"
    "大爷：那要看谁批。有批条的，光明正大；没批条的，跟我打声招呼也行。上个月有人拿走一把K头的，说是会长批的。批条贴墙上，我瞅了一眼——纸是好纸，章是红的。就是那字，不像学生写的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "大爷，批条上的章——学校有几枚红章？"
    "大爷：三枚。公章、财务章、校长私章。私章最大，一盖半个格。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "批条上那枚呢？"
    "大爷：私章。半个格都占满了。"
    "盖章的人不怕占地方，占地方的东西，都是有人撑腰的。名单和纸条，我把两张纸并排对着灯看：排班表上“李成”的登记字迹是右手正楷，齐得跟打印的一样；纸条上是左手字，上挑。两份字不是同一只手，但“齐”是同一个齐法。我把这一条进了右栏：入职登记和批条，同一只手；纸条，另一只手。三只手，一个转学的学生，认识的手不超过五只。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "字什么样？"
    "大爷：齐。齐得跟打印的一样。学生写字谁有那么齐？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "大爷，那张批条还在墙上吗？"
    "大爷：撕了。第二天就撕了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁撕的？"
    "大爷：来了个戴眼镜的，撕完还问我“这章是真的吧”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么答？"
    "大爷：我说真的。他脸就白了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么白？"
    "大爷：真章的白，假章的也白。我这双眼睛分得出来，他那张脸分不出来。"
    "批条的线索，我做了一份素描：A4纸，纸白，边缘齐，章盖在右下，红色，油量足——新章；字横平竖直，横平竖直得过分。他把素描给了方远。"
    voice "voice/ch13/ch13_0600_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "三个特征，够了。字的特征库我可以建一个——谁写的，字会自己认。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "字也会认人？"
    voice "voice/ch13/ch13_0602_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "字是人走出来的脚印。脚印不认人，但认路。"
    "批条素描交出去的第二天，方远给了回音。"
    voice "voice/ch13/ch13_0603_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "特征库建好了。库里有两千多个学生的字。匹配中，48小时出结果。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "能加急吗？"
    voice "voice/ch13/ch13_0605_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不能。加急的准确率掉三成。你要准，还是要快？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "要准，等四十八小时。"
    voice "voice/ch13/ch13_0607_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那就不催。催我也不加急。"
    "我把打印出来的特征表钉在墙上，钉子敲得很轻——这面墙已经贴满了，每一颗钉子都是我自己的手钉的。大爷择着豆角，择完一把，又抓一把。我出了器材室，把“齐得跟打印的一样”进了右栏。活动室那边，会还在开。"
    voice "voice/ch13/ch13_0608_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "钥匙我见过，器材室的。我会跟校长说，陈朗是帮学生会办事的。"
    voice "voice/ch13/ch13_0609_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "周叙。"
    voice "voice/ch13/ch13_0610_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯？"
    voice "voice/ch13/ch13_0611_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你每一次都在。"
    voice "voice/ch13/ch13_0612_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……我在帮他收尾。他这个人藏不住事。"
    "我看着陈朗。陈朗的鼻子红了，右手在抖。我心里过了一遍那杯五分糖的奶茶，过了一遍白板上的红砖屑，过了一遍三点钟的鞠躬。他知道代价，他选了相信。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我信会长，也信陈朗。谁再查，就是不信我。"
    "陈朗攥着那张纸条，钥匙圈上的红绳结硌在掌心——他把纸条又攥紧了一分。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "做了最后一个动作：把桌上那把K-07拿起来，塞回陈朗手里。拿着。丢了器材室不赔。"
    $ vn3_focus("linmo")  # [vn3-wire]
    "钥匙圈上的红绳结硌在两个人手心里，他没有说“我信你”。话音落地，方远合上了电脑。"
    "红绳结他摘下来，系在了钥匙圈里层——小满的东西，他不往外面挂。"
    voice "voice/ch13/ch13_0615_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "好。数据不会骗人。你们随意。"
    "他退了群聊，屏幕上“方远已退出”，灰的。退群之前，他在群里发了最后一条。"
    voice "voice/ch13/ch13_0616_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "最后说一句。数据我留着，等你们来取。我不删。"
    "然后才是那行灰色的“已退出”。门关了，但钥匙没销——他在门上留了话。"
    voice "voice/ch13/ch13_0617_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "追出去：方远！远哥！——门关上了。"
    "陈朗在门口站了一会儿，回来的时候手里拎着方远落在椅子上的外套。"
    voice "voice/ch13/ch13_0618_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他没拿外套。"
    voice "voice/ch13/ch13_0619_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "放这儿。他会回来拿。"
    voice "voice/ch13/ch13_0620_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他要是不回来呢？"
    voice "voice/ch13/ch13_0621_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就送到打印店。"
    "陈朗把外套叠成方块，叠得很平，放在方远坐过的那把椅子上。屋里剩下四个人，宋辞把白板上那张截图看了最后一遍，看了很久。"
    voice "voice/ch13/ch13_0622_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两张里都有他，一张差两分钟。"
    "他说完往门口走，走过我身边时，停了两秒。"
    voice "voice/ch13/ch13_0623_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你在练习相信人。练错了成本很高。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "练错了怎么办？"
    voice "voice/ch13/ch13_0625_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "重来一遍。你还有重来的本钱。他——"
    "宋辞看了眼门口的方向，没说下去。"
    voice "voice/ch13/ch13_0626_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他本钱比你少。"
    "他没说“意味着什么”，把椅子推回去，推得跟原来一样齐，走了。方远收拾电脑前，把白板擦了，擦得很干净；只有左上角一个时间戳没擦：15:07。他留的钩子。"
    "晚上我路过机房，灯亮着。门缝里，方远坐在屏幕前，没回头，屏幕的光把他的影子钉在墙上。我敲了两下门。"
    voice "voice/ch13/ch13_0627_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据在跑，别进来。"
    "门没锁。我的手放在门把上，停了三秒，收回来了。他没推，从兜里摸出一张便签，写了一行字，从门缝塞进去。"
    "“对不起。数据我留着。”门里的键盘声停了两秒，门开了一条缝，一只爪把便签拿进去了；门又关上，灯还亮着。"
    "傍晚散会后，活动室空了一会儿。白板上15:07还在，宋辞推齐的椅子在原位，桌上留着半杯水——周叙续给方远的，方远没喝。半杯水在桌上站到晚上，谁都没动；有些东西留在原地，是因为每个人都在等别人先伸手。拿便签的那一眼，我看清了：没有恨，只有四个字的眼神——“我早说过”。门关上之后，机房的键盘声比刚才快了。"
    "夜里，群聊安静得反常。我翻聊天记录，翻到两条私聊的影子。陈朗私聊周叙：老大，对不起。箱子的事，我认。周叙隔了二十分钟才回，回的只有四个字。"
    voice "voice/ch13/ch13_0629_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "吃饭了没。"
    voice "voice/ch13/ch13_0630_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "还没。"
    voice "voice/ch13/ch13_0631_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "食堂十点关门。跑步去。"
    "两个人的账，用四个字清了一半；剩下的一半，得等陈朗自己跑完。"
    "散会的时候，宋辞收拾好书包，在门口停了停。"
    voice "voice/ch13/ch13_0632_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你保住了两个人。他一个人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数据还可以再给我看。"
    voice "voice/ch13/ch13_0634_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他给过一次了。没有下次。"
    "散场前，陈朗把那颗橘子糖剥了，掰了一半给我。"
    voice "voice/ch13/ch13_0635_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "两毛钱的糖也有芯。你尝尝，芯是酸的。"
    "我尝了，芯确实是酸的。"
    voice "voice/ch13/ch13_0636_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "像不像我们？外头甜，里头酸。像！"
    "陈朗把这个比方一路说给宋辞听，宋辞没接话。宋辞把白板上那个15:07抄进了本子，抄完说：等方远回来，这张白板还在。"
    "夜里十一点，陈朗的消息进来。"
    voice "voice/ch13/ch13_0637_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，对不起。今天的事，是我连累你跟远哥。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不连累。你自己去还的钥匙。"
    voice "voice/ch13/ch13_0639_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妹让我谢谢你。她说……她说让我把照片发给你看。"
    "一张照片：小满趴在窗口，手里举着一张手绘的感谢卡，卡上画着五个小人手拉手，其中一个戴着围巾。"
    voice "voice/ch13/ch13_0640_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她说戴围巾的是老大。她分的。她自己分的！"
    "我盯着那张照片看了很久，五个小人，没有耳朵。他回了一个字：好。十一点半，周叙的消息进来。"
    voice "voice/ch13/ch13_0641_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你今天替我担了。这笔我记着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记在哪？"
    voice "voice/ch13/ch13_0643_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "台历上。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连这个都记？"
    voice "voice/ch13/ch13_0645_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我这台历上记三种东西——债、日子、对不起。你这算债。"
    "过了一分钟，他又补了一条。"
    voice "voice/ch13/ch13_0646_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "十一月十三日，记：林默替周叙担了一次。利息按年算。"
    "我不知道该说什么，这个人连人情都要记账。他最后回的是：别记我。记陈朗。他今天最难。周叙隔了半分钟才回。"
    voice "voice/ch13/ch13_0647_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "好。听你的。"
    "隔了一夜，我才知道他真的改了台历。十一月十三日那一行，原来写的“我”，涂掉了，旁边添了“陈朗”；涂得很干净，但涂改液下面，原来的字隔着纸还能摸出印。他记别人的账，字都用力。"
    "夜里我在右栏写了三条。“批条：纸齐、章新、字齐——三个特征，可查。”"
    "“机房门缝的纸条被收下了——门没关死。”"
    "“周叙听我的，改了台历。”"
    "写完第三条，我停了笔。我在这个五人组里开始有位置了：有位置，就有分量；有分量，说出去的话就有代价。我把这一页折了右上角——查完的，才折右上。"
    "第二天早上，陈朗把三包肉干拍在我桌上：原味、香辣、五香。"
    voice "voice/ch13/ch13_0648_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "任选！选完就不许再想内鬼的事！选完就算翻篇！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "翻篇靠肉干？"
    voice "voice/ch13/ch13_0650_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "靠肉干加靠你！双保险！"
    "他把三包肉干摆成扇形，等我选，我选了香辣。"
    voice "voice/ch13/ch13_0651_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "好眼光！香辣是小满最爱的口味！你跟她一个口味，缘分！"
    "同一天早上，机房门上贴了一张新便签。“数据在019。取件码：你的生日。”"
    "我盯着取件码看了很久。方远的系统里，取件码都是随机数；用生日做码，是他把一个“可以托付”的标记，埋进了自己最严的柜子里。下班前，我去取了019的镜像：一块移动硬盘，还温着。原盘留在机房——方远说那台机器不能搬，搬一次，账就断一次。我在台账上给它记了一笔：019-M，原盘号仍是019。我把硬盘放进怀表旁边那个兜，最贴身的那个。"
    "傍晚，我路过学生会，门虚掩着，台历摊在桌上。十一月十三日那格，“陈朗”两个字旁边，多了一颗手画的星星；我给记账的事件分级，星星是重要。我翻回去看十月，十月那一格是空的，没有星星；九月那一格有一颗，画得很轻，压在“家宴”两个字上面。我退出去的时候把门原样掩好，虚掩的门，虚掩回去，角度对齐。"
    if flag_lin_silent:
            "走廊那段我咽了回去。方远的第三张截图，比记忆里更沉。"
    if flag_group_calm:
            "群里的风向被稳住了——有人替会长说了话：他也为这个班熬过通宵。"
    if flag_chen_backed:
            "我那句是“我信陈朗”。方远合电脑的动作，慢了半拍。"
    menu:
        "公开为周叙作保":
            $ flag_lin_guarantee = 1
            jump ch14
        "公开为陈朗作保":
            $ flag_chen_backed = 1
            jump ch14
        "让方远当场交出证据":
            $ flag_evidence_public = 1
            jump ch14
        "课后再去问陈朗":
            $ know_chen_key = 1
            jump ch14

label sc_505863f_CH14_____:
    label ch14:  # 📍 标记点
        $ vn3_unlock_chapter("ch14")  # [vn3-progress] 章节解锁 ch14
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg old_school_ext_night")  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    "入冬第一场风是周四刮起来的，风从北边山口压下来，把操场上的白线吹成一条浅灰，旗杆上的绳整宿在响。我出门前往兜里塞了两副手套，一副自己的，一副厚的；厚的那双是前天在小卖部挑的，挑了十分钟，店员小妹问要不要帮忙，我说不用，他要能翻出五指的那种。宋辞在校门口等他，帽衫的帽子戴着，两只耳朵在里面支成两个小帐篷。"
    voice "voice/ch14/ch14_0652_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你带手套了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "两副，一副自己留，一副给你。"
    voice "voice/ch14/ch14_0654_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……"
    "他接了厚的那副，戴上，五指张开，攥上，又张开，试了两回。"
    voice "voice/ch14/ch14_0655_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "尺寸正好。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你手小，戴着合适。"
    voice "voice/ch14/ch14_0657_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不是手小。是你记得。"
    "他说完这句就往里走，走得比平时快，耳朵在帽子里支着，一直没放下来。风把教学楼的暖气吹得半死不活，走廊里三十几个人在等暖气，暖气片是凉的，只有贴墙那一小截有点温。宋辞把手套摘下来，贴在暖气片上烘，烘了十秒，又戴上。"
    voice "voice/ch14/ch14_0658_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "暖气比人诚实。凉就是凉，不装热。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "人也诚实。装热的人最不诚实。"
    voice "voice/ch14/ch14_0660_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这句进右栏。你自己说的，我不改字。"
    "我从兜里摸出本子，左栏写了日期，中栏写了四个字“暖气不热”，右栏把我那句话抄进去，抄完还把字往边上挤了挤，给后面留位置。两人贴着宣传栏走，旧通知被新通知压了半边，露出来的那半张上印着巡逻时段——整点出发，整点四十分回。"
    voice "voice/ch14/ch14_0661_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "中间二十分钟空档。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连这个都记？"
    voice "voice/ch14/ch14_0663_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我什么都记。忘了会疼。"
    $ vn3_focus("songci")  # [vn3-wire]
    "他的账本一页分三栏：左栏日期，中栏事件，右栏“看见”，右栏的字最小，挤在最边上。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "右栏写的都是什么？"
    voice "voice/ch14/ch14_0666_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "看见的东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "比如什么，举个例子。"
    voice "voice/ch14/ch14_0668_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "比如——11月8日，晚。走廊灯只亮一半。有只老鼠从消防栓后面过。它怕跺脚。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你也怕跺脚？"
    voice "voice/ch14/ch14_0670_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我们胆子小的都怕。怕是天生的，记也是天生的。"
    "右栏最近添了三条，他翻给我看了两条。"
    "“周一，食堂。周叙素菜推陈朗，荤菜全光。为什么是素菜。”"
    "“周三，体育馆。教导主任查登记只查一页。为什么只查一页。”第三条压在他手心底下，没翻出来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第三条是什么？"
    voice "voice/ch14/ch14_0672_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "还没想通。想通了再给你。"
    "出发前一晚熄灯以后，方远的短信一条一条进来，像下棋。"
    "“一、22:00集合，22:30进，23:30前必须出来。”"
    "“二、失联超过十分钟，其他人在缺口集合，不许回去找。”"
    "“三、看什么记什么，回来写下来，不许用嘴对答案。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "回了三条：收到、收到、收到。方远又补一条。"
    "“四、你的怀表不带回。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么不带？"
    voice "voice/ch14/ch14_0675_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "金属反光。你的表盖太亮。"
    "我把怀表留在枕头边，转学以来第一次跟表分开过夜。上弦时我数圈，八圈半，数到一半忘了，又从头数——哥哥教过我：数忘了就重新数，别糊过去。表放在枕边，我躺下，又坐起来，把表往枕头底下推了两寸；推完躺回去，手伸到枕头底下摸着表盖，摸了一会儿，我把手抽回来，放在被子外面。第二天早上，表还在走。"
    "傍晚出发前，两人去器材室借手电。门半开着，大爷坐在门里修一只秒表，桌上摊着三枚红章，印泥盒敞着，红得发黑。"
    "大爷：借什么？"
    voice "voice/ch14/ch14_0676_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "手电两支。还有撬棍。"
    "大爷：撬棍不外借。上次借的人还回来，少了一截漆。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "是哪一次借的？"
    "大爷伸出三根手指，点了点桌上最左边那枚章。"
    "大爷：三年前那次。左手拿的，走的时候还把门给我带上了。讲礼貌的贼，最难防。"
    "他把手电推过来，推之前先在登记本上写了两个字：左手。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记这个干什么？"
    "大爷：记手，不记脸。脸会换，手不会。你这只手虎口有茧——写字写的，不是干活写的。"
    "宋辞在旁边把这句话抄进右栏，抄完看了我一眼。器材室出门右拐三十步，扫地的大爷正把落叶往墙根扫，风一过，扫好的堆又散；他也不恼，重新扫。"
    voice "voice/ch14/ch14_0679_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他不气。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "已经扫第三遍了。"
    voice "voice/ch14/ch14_0681_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "气也没用。风不认人。"
    "地下入口在旧校舍背面，要绕两个拐角。傍晚的旧校舍只剩一线橘色，墙根枯草被风压得往一个方向倒。挂锁是新的，锁鼻上有焊点，亮的，焊渣落在地上，没人扫。我蹲下，用纸包了一粒焊渣，收进记事本夹层，纸上写了日期；这样的纸包我包了三粒——一粒给方远，一粒夹进宋辞的本子，一粒自己留着。焊渣里混着两个烟头，烟头是掐灭的，掐得很齐，鞋底踩不出这种边。"
    $ vn3_show_cg("cg08")  # [vn3-cg] cg08
    $ persistent.vn3_cg.add("cg08")  # [vn3-cg] cg08
    voice "voice/ch14/ch14_0682_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "焊的。两周之内。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道是两周？"
    voice "voice/ch14/ch14_0684_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "焊点没锈。焊渣没扫。施工急，赶在巡逻制度上线之前。"
    "锁上线，巡逻在后，有人先怕了。他蹲下去看焊点走向：从左往右，焊枪口是左手压的角度。"
    voice "voice/ch14/ch14_0685_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "左撇子。"
    "我想起器材室那三根手指。总务处的领用单上没有名字，谁焊的，单子上也不会有。宋辞在门口站了一会儿，抽了抽鼻子。"
    voice "voice/ch14/ch14_0686_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "消毒水味。新的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这地方怎么会消毒？"
    voice "voice/ch14/ch14_0688_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "除非下面常有人进出。进出之前，先洒药水。"
    "他蹲在门框边，铅笔尾敲了两下，忽然停住，敲的节奏比在活动室快半拍。通道里潮，我鞋脱在了台阶上头，光脚跟在他后面。"
    voice "voice/ch14/ch14_0689_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这地方我梦到过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "梦到什么了？"
    voice "voice/ch14/ch14_0691_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "有个人会在这里倒下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "梦里倒下的是谁？"
    "宋辞按了按胃，站起来，答得很慢。"
    voice "voice/ch14/ch14_0693_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "梦里看不清脸。倒下的时候，手会先撑住地。"
    $ vn3_hide_cg("cg08")  # [vn3-cg] cg08
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "陈朗？运动会他抽筋，就是手先撑的。"
    "宋辞看了我一会儿，才开口。"
    voice "voice/ch14/ch14_0695_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……嗯。也可能。"
    "他答得太快。我把这句话记下，没写在本子上，记在耳朵里。"
    "回程绕到围墙外。一个背影从视野边缘走过：外八字，左手提着什么，右手空着，步子不快不慢，每一步都一样长。宋辞脚步没停，从兜里掏出本子，边走边写两行，写完塞回兜里，全程没抬头。"
    $ vn3_focus("linmo")  # [vn3-cg] cg12 期间不登台、不出名牌
    $ vn3_show_cg("cg12")  # [vn3-cg] cg12
    $ persistent.vn3_cg.add("cg12")  # [vn3-cg] cg12
    "墙根底下扣着一只鞋。灰白面，鞋带散着，鞋面沾了灰，鞋尖对着巷子口。"
    "陈朗蹲下去，指尖碰了碰鞋帮：“这鞋的码偏小，不是咱们队里的号。”"
    $ vn3_focus("linmo")  # [vn3-cg] cg12
    vn3_linmo "看看鞋底。土是新的，踩过不久。"
    "他蹲在那儿没起身，我站在他身后，墙根的风把两个人的影子压在砖墙上。"
    "谁掉在这儿，人怎么没回来捡——这话他没问出口，我也没接。"
    $ vn3_hide_cg("cg12")  # [vn3-cg] cg12
    voice "voice/ch14/ch14_0696_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "看到了。第三条写全了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "写了什么？"
    voice "voice/ch14/ch14_0698_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写全了就行。内容你们以后从别的地方知道。从别人嘴里知道，比从我这里知道好。"
    "他把本子按了按，按的是最后一页；那页从转学第一天起就是白的。半路他在台阶上蹲下来写了几行，写完看一遍，撕了。撕之前，我瞥见最上面一行小字：编号07。纸进垃圾桶之前被攥进拳头，攥纸的那只手在抖——不是冷，他戴着手套。"
    voice "voice/ch14/ch14_0699_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别捡。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我没想捡。"
    voice "voice/ch14/ch14_0701_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你就是想捡。"
    "校医室走廊的灯比教室亮。宋辞在门口停了一步，这次进去了。登记本推过来，他一笔一笔填，填完对护士说：名字写宋辞，别写外号。"
    "护士翻着登记本嘀咕：你上次开的药还没吃完，又来。这个月第五回了，跑得比复查都勤。"
    voice "voice/ch14/ch14_0702_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "复查一学期两回。记档，一天一回。"
    "护士：你这账记得比我们科室的账都清。"
    voice "voice/ch14/ch14_0703_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我练过。"
    "护士把药推过来，顺手在单子角上写了个“5”。"
    "护士：第五回。我也记一笔。"
    "宋辞看了一眼那个“5”，没说话，把单子折成四折。缴费单上有“自费”两个字，我问了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "胃药学校不能报吗。"
    voice "voice/ch14/ch14_0705_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "学校报的药，进档案。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "进档案会怎样？"
    voice "voice/ch14/ch14_0707_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "会让人知道我吃什么药、多久吃一次、病到什么程度。要是有人想知道我哪天最虚弱，翻翻档案就知道了。"
    "我没再问。宋辞连自己的虚弱都不肯上账。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你不疼的时候写什么？"
    voice "voice/ch14/ch14_0709_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写不疼。疼的日子有人记，不疼的日子也要有人记。不然结局就只剩下疼了。"
    "出来的时候，他把缴费单夹进稿纸，夹在最后一页后面。"
    voice "voice/ch14/ch14_0710_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "留在纸上的，才作数。"
    "走到楼梯口，他摘下一只手套，递回给我。"
    voice "voice/ch14/ch14_0711_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这只还你。明天我用自己的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "尺寸不合适？"
    voice "voice/ch14/ch14_0713_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "尺寸对。戴别人的东西会想着欠。欠着不好写账。"
    "我接过来，捏了捏，里面还是温的。他把两副手套分开收：自己那副塞进左兜，宋辞还回来那只塞进右兜；左兜是自己的，右兜是别人还的，他分得清。"
    "回宿舍绕经食堂。阿姨正在收档，看见宋辞，从蒸箱里拿了个还温的馒头塞给他。"
    "阿姨：凉的别吃。你胃。"
    voice "voice/ch14/ch14_0714_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我没说要。"
    "阿姨：我也没问你要不要。"
    "宋辞把馒头掰了一半给我。我接了，另一半宋辞自己拿着，没吃，捂在手心，捂到宿舍门口才咬了一口。宿管在门口登记晚归，抬头看了一眼宋辞的帽子。"
    "宿管：帽子摘了。耳朵得看见。"
    voice "voice/ch14/ch14_0715_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "冷的。"
    "宿管：登记要看见耳朵，规定。你耳朵又不咬人。"
    "宋辞摘了帽子，两只耳朵出来，绒毛上有一层白霜。宿管看了一眼，把登记本推过去，又补一句：明天暖气修好。"
    voice "voice/ch14/ch14_0716_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "明天几点？"
    "宿管：不知道。你问这个干什么？"
    voice "voice/ch14/ch14_0717_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "记一下。"
    "我回宿舍脱外套，外套上粘了一层白毛——换毛期，暖气一冷，毛掉得凶。他拿粘毛滚筒滚了三遍，滚下来的毛团成一球，扔进垃圾桶之前看了一眼，又捡回来，收进纸包。他也不知道为什么捡，有些东西落地了，就该有人收。"
    "夜里十一点，方远的消息进来：焊渣照片收到，编号010。"
    voice "voice/ch14/ch14_0718_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "锁是新的，焊是旧的？两种可能。一，锁芯旧、锁鼻新，换的只是鼻子。二，焊过两次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么判断？"
    voice "voice/ch14/ch14_0720_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我看数据。明天我去拍。"
    "我把“010”写进右栏。纸包编号和U盘编号，我分开记——两套编号，两条线。"
    menu:
        "追问梦的细节":
            $ know_song_dream = 1
            jump ch15
        "先带宋辞回宿舍":
            $ flag_song_home = 1
            jump ch15
        "绕建筑找别的入口":
            $ know_entrance_locked = 1
            jump ch15
        "拍焊锁发给方远":
            $ flag_fang_venue = 1
            jump ch15

label sc_1e763921_CH15_______:
    label ch15:  # 📍 标记点
        $ vn3_unlock_chapter("ch15")  # [vn3-progress] 章节解锁 ch15
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg playground_dusk")  # [vn3-wire] ch15 开场改黄昏操场，与"晚自习""这么晚"口径对齐
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    $ flag_chen_confession = 1
    "天台点完的箱子刚封上，夜风吹得后颈发凉。"
    "晚自习散场，操场只剩跑道灯，灯把塑胶跑道照成一条暗红的河。我在记事本上划掉一格：离家的第十个月零十四天。"
    "陈朗在看台口站着，手里两瓶运动饮料，已经等了四十分钟，看了两次表。我走上看台时数了数台阶——十二级，陈朗站在第三级上，那个位置刚好能看见整条跑道。"
    "那天下午训练，陈朗摔了一跤。直线跑，没人碰他，自己摔的，膝盖蹭掉一块皮。老教练跑过去，他摆摆手自己爬起来。"
    voice "voice/ch15/ch15_0721_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没摔稳！就是没摔稳！"
    "老教练：平地摔跤的人，心里有事。"
    "老教练蹲下去看他的膝盖，看完从兜里摸出一张创可贴，撕开之前先吹了吹灰。"
    "老教练：贴上。跑吧。心里的事，跑完再说。"
    "陈朗没跑。他站在原地，把创可贴按了三下，按到胶都软了，这才把一瓶饮料递过来；自己那瓶没开，瓶壁上全是手汗。"
    voice "voice/ch15/ch15_0722_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默。我有事瞒着你们。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说，我听着。"
    voice "voice/ch15/ch15_0724_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我……"
    "他开了三次头。第一次“阿默”，第二次“那个”，第三次“我——”。第四次，他从兜里摸出一份东西，像要出示一份证词。"
    voice "voice/ch15/ch15_0725_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我在帮校长做事。查学生作弊。"
    "他把一叠名单递过来，几页纸，名字后面标着科目，递过来的时候手都在抖，纸角跟着颤。名单是打印的，页脚有一行小字——打印份额编号，每一页都有。"
    "我把编号抄进记事本。这个格式我见过：教务处的打印机编码规则，三段式，中间一段是月份。这份名单是十一月打印的，可第一页的日期是手写的——八月末那一周，许闻记录断掉的那一周。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这日期……"
    voice "voice/ch15/ch15_0727_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "名单是那时候建的老底子，我后面只往里添名字。怎么了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没什么。继续。"
    voice "voice/ch15/ch15_0729_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他说这是勤工俭学。我妹等手术，八万。我停不了，停不了。"
    "他的右手一直在抖。我想起那杯五分糖的奶茶。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "名单给谁用？"
    voice "voice/ch15/ch15_0731_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "给校长。别的我不知道，他不让我问。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么告诉我们？"
    voice "voice/ch15/ch15_0733_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你们再查下去，会查到我头上。我不想骗你们。"
    "他把手机扣在膝盖上，扣了两次才扣稳。搬器材那天的事，他讲得比坦白本身长。那天校长站在器材室门口，看他扛完最后一只箱子，从兜里掏出一瓶水，拧开了递过来。"
    voice "voice/ch15/ch15_0734_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "孩子，跑得快的人不吃亏。"
    voice "voice/ch15/ch15_0735_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我接的时候手都在抖。不是累的！是有人看得起我。我爸都没这么跟我说过话。"
    "我也没提醒。提醒了，他今天就不会坐在这里把真话说出来。"
    voice "voice/ch15/ch15_0736_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我第一次帮他做事，是搬器材。就那一次，一瓶水。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第二次呢？"
    voice "voice/ch15/ch15_0738_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "第二次他没给水。他说“上次那瓶好喝吗”。我说好喝。他说“那就再干一次”。"
    "他停了两秒，开口时声音低下去。"
    voice "voice/ch15/ch15_0739_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我那会儿觉得，这人真记得我。"
    "风把看台上的塑料袋吹得哗啦响，撞在栏杆上，挂住了。陈朗伸手把它解下来，团成一团塞进兜里。"
    voice "voice/ch15/ch15_0740_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "塑料袋也换钱。一分。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你什么都捡。"
    voice "voice/ch15/ch15_0742_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "捡东西不丢人。丢人的是捡了还不好意思。"
    "下看台之前，他把喝空的瓶子捏扁，塞进栏杆上的网兜。"
    voice "voice/ch15/ch15_0743_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "瓶子换钱。一个一毛。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你今天说了三次钱。"
    voice "voice/ch15/ch15_0745_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "钱说了三遍，才敢想第四遍。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第四遍是什么？"
    voice "voice/ch15/ch15_0747_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不告诉你。说出口就不灵了，这个是玄学！"
    "他掏出手机翻出一段视频，视频里小满对着镜头练深呼吸——术后康复训练，护士教的，配文：妹妹给哥哥加油。背景是医院走廊，墙上贴着一张蜡笔画：一个人在跑，跑在最前面，胸前挂着号码布“1”。"
    voice "voice/ch15/ch15_0748_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满画的。她说哥哥跑第一。她说跑第一就不喘了。"
    "他看了一遍，把手机收回兜里，动作很轻，像怕碰碎了。"
    voice "voice/ch15/ch15_0749_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满管你们都叫哥哥。她说哥哥们都是狼变的，特别厉害。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我不是狼变的。我就是狼。"
    voice "voice/ch15/ch15_0751_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那更厉害。"
    "我没接话，等着他往下说。"
    voice "voice/ch15/ch15_0752_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "叫顺口了。挺土的吧，我以后还叫。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "随你，你想怎么叫都行。"
    "看台下面有人在喊陈朗的名字，喊了两声。陈朗探头看了一眼，没应。"
    voice "voice/ch15/ch15_0754_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妈。她来接我。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这么晚？"
    voice "voice/ch15/ch15_0756_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她每天这个点来。站在校门外面，不进。她说进门要登记，登记了就像来讨债。"
    "我往栏杆下看。校门口的路灯下站着一个人，手里提着一个保温桶，桶上裹着一层毛巾。"
    voice "voice/ch15/ch15_0757_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "汤。她怕凉了。"
    "他把两个空瓶塞进书包，站起来，又坐下。"
    voice "voice/ch15/ch15_0758_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，我爸今天打电话，问我跑了几秒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "几秒？他还问了什么？"
    voice "voice/ch15/ch15_0760_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他没问我做没做亏心事，没问我吃没吃饱。他只问秒数。"
    "他说完自己笑了一下，笑意没到眼睛里。"
    voice "voice/ch15/ch15_0761_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我爸的世界里只有秒数。我妹的世界里有我。我妹比我爸富有。"
    "走之前，他把今天给出去的东西列了一遍。"
    voice "voice/ch15/ch15_0762_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "奶茶一杯三块五，肉干六块，瓶子两毛。加起来不到十块。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你算这个干什么？"
    voice "voice/ch15/ch15_0764_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我给人的都是小的，大的给不起。"
    "他说“给不起”的时候，右手又抖了。缴费单上的八万，隔着一个“勤工俭学”。陈朗忽然又开口，声音放轻了。"
    voice "voice/ch15/ch15_0765_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，你说人要是能只靠跑步活着就好了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch15/ch15_0767_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑步不算账。跑了就是跑了，不用想值不值。"
    "他说完自己愣了一下，像这句话不该这么重。"
    voice "voice/ch15/ch15_0768_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "呸呸呸，说啥呢！冰棍！就是冰棍！"
    "下看台的时候他一路数台阶，嘴里报着数。"
    voice "voice/ch15/ch15_0769_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "十二级。我数着下去的。来的时候三级就等着了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么三级？"
    voice "voice/ch15/ch15_0771_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "三级矮，坐着等不累。"
    "他把数台阶这件事做得跟训练一样认真。连等人的台阶都要数清楚——他这个人，把所有事都当成跑来对待。跑就有终点，有终点就不慌。跑到一半他停下来，扶着栏杆回头。"
    voice "voice/ch15/ch15_0772_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默。我初一来过这学校，站在栏杆外面看。操场真大，我心想考上就天天在这儿跑。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "考上了。"
    voice "voice/ch15/ch15_0774_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "考上了。跑得最多的不是操场，是校长室到器材室，三百米，我拿秒表量过，一天四回。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "量它干什么？"
    voice "voice/ch15/ch15_0776_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "量了才知道自己跑了多远。量了……就当自己还在操场上。"
    "跑下看台之前，他把手机里的名单翻到最后——删，还是不删。他盯着屏幕看了一会儿，没删。"
    voice "voice/ch15/ch15_0777_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "删了就没有证据了。我留着——留着当把柄，也留着当绳子。哪个先勒到我，我就用哪个。"
    "他把手机塞回兜里，跑进路灯的光里，影子一截一截的。我把名单的日期抄进记事本，抄完在旁边画了个问号：八月末建的老底子，那时候陈朗还没进这个局。建名单的，另有其人。"
    "他把编号抄给方远。半小时后方远回了话。"
    voice "voice/ch15/ch15_0778_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "编号格式对上了。教务处打印机，三段式编码，中间段是月份。打印地点：教务处。打印时间：本月。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "地点对，时间对。"
    voice "voice/ch15/ch15_0780_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这份名单是在校内打印的。打印的人，用的是教务处的纸——同一种制式纸。"
    "我想起陈朗书包侧袋里那沓印着表格线的纸。同一批货。我把两条线索并排写进右栏，中间画了个加号。"
    "第二天中午，食堂。陈朗端着盘子从打菜窗口过来，盘子里两块肉，一块夹给了宋辞，一块夹给了我。"
    voice "voice/ch15/ch15_0781_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不爱吃肉，我吃素！"
    "宋辞把肉很快夹了回去，筷子没停。"
    voice "voice/ch15/ch15_0782_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你昨天跑了十二级台阶，今天跑三百米。你吃。"
    voice "voice/ch15/ch15_0783_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你胃不好——"
    voice "voice/ch15/ch15_0784_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我胃不好，不是我不吃东西的理由。你腿软，才是理由。"
    "陈朗没话了，低头把两块肉都吃了，吃得很快，像怕谁反悔。我在右栏写：他把肉让出去的时候，尾巴是垂的；肉吃回来，尾巴才抬。"
    "回宿舍的路上，操场的灯灭了。我在门口碰到老教练，老教练推着一辆旧自行车，车筐里放着一卷麻绳。"
    "老教练：这么晚。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在看台，跟陈朗坐了一会儿。"
    "老教练：陈朗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "嗯，他刚走。"
    "老教练把车支好，从兜里摸出烟，没点，叼着。"
    "老教练：那孩子跑得快。快的人有个毛病——觉得慢下来就是错。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "慢下来会怎样？"
    "老教练：慢下来才知道自己跑的是什么。他不敢。"
    "他把烟收回兜里，蹬上自行车，临走又开口。"
    "老教练：他学费分三期。第一期是我垫的。他每个月还我五十，还到第三个月，我让他停了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么让他停？"
    "老教练：他还的时候手抖。我要一个手不抖的学生，不要一个手抖着还钱的学生。"
    "老教练骑走了。车链子响，响得很匀。我站在原地，把“分期付款”写进右栏。写完又添一行：手抖着还钱的人，跑不快。"
    "第二天早自习，陈朗在他桌上放了三包肉干，原味、香辣、五香。"
    voice "voice/ch15/ch15_0790_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "任选！选完就不许再想内鬼的事，选完就翻篇！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "翻篇靠肉干？"
    voice "voice/ch15/ch15_0792_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "靠肉干加靠你！双保险！"
    "他把三包摆成扇形，等我选。我选了香辣。"
    voice "voice/ch15/ch15_0793_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "好眼光！香辣是小满最爱的口味！你俩一个口味，缘分！"
    "我把肉干收进抽屉，没吃。抽屉里已经有两包没拆的。"
    menu:
        "替他保密":
            $ flag_chen_secret = 1
        "转头告诉周叙":
            $ flag_chen_told_zhou = 1
        "转头告诉方远":
            $ flag_chen_told_fang = 1
        "让他把钱退回去":
            $ know_chen_trapped = 1
    menu:
        "陪陈朗加练到熄灯":
            $ rel_chen += 1
            "他把最后一圈让给我跑：“给阿默刷个记录。”"
            jump ch16
        "帮周叙誊周报":
            $ rel_zhou += 1
            "他核完数字说：“你的字适合做档案。”"
            jump ch16
        "陪宋辞去医院取药":
            $ rel_song += 1
            "医生问家属呢，他指了指我，我俩都没纠正。"
            jump ch16
        "帮方远把服务器搬到打印店":
            $ rel_fang += 1
            "他擦完汗说：“下次直接叫我。别一个人扛。”"
            jump ch16

label sc_30565ce2_CH16_____:
    label ch16:  # 📍 标记点
        $ vn3_unlock_chapter("ch16")  # [vn3-progress] 章节解锁 ch16
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg library_day", [bg_push_slow])  # [vn3-wire]
        $ vn3_bgm("rain")  # [vn3-wire] bgm:rain
    "宣传栏贴出新通知：校园安全巡逻队，学生会主办，五人编组，落款周叙。巡逻日记，林默记了三条。"
    "“17:02，东门出发。经过教学楼，值日生在擦黑板，黑板上没有字。”"
    "“17:19，经过食堂。后门的货车在卸货，司机在抽烟。”"
    "“17:31，经过行政楼。三楼亮着两盏灯——校长室和档案室。”"
    "三条里没有一条可疑。可我把三条都留了下来——哪天出了事，这三条就是“当时一切正常”的证据。我把数字先在草稿上排了一遍，才誊到本子上——手上有算账的习惯。"
    "报名表就贴在旁边，五个名字已经填好了，字迹工整。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁替我们填的？"
    voice "voice/ch16/ch16_0795_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我填的。省得你们手冷。"
    voice "voice/ch16/ch16_0796_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我什么时候答应的？"
    voice "voice/ch16/ch16_0797_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你巡半圈就行，就当散步。走不动的路段我替你。"
    "宋辞盯着我看了两秒，没再说话。"
    voice "voice/ch16/ch16_0798_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大机智！以后谁也别想摸黑乱窜！"
    "周五下午发装备，一人一个红袖章，一台对讲机。陈朗把袖章套上，胳膊绷得笔直，对着窗户照了三回。"
    voice "voice/ch16/ch16_0799_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "有身份！戴上这个我走路都带风！"
    "宋辞把袖章塞进了帽衫兜里。方远把对讲机别在了颈绳上，和U盘排成一排。陈朗戴上袖章之后去食堂，师傅多给了他半勺菜，他端着盘子回来，脸上一本正经。"
    voice "voice/ch16/ch16_0800_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这是身份的力量。"
    voice "voice/ch16/ch16_0801_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这是师傅怕你。"
    voice "voice/ch16/ch16_0802_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "怕我什么？"
    voice "voice/ch16/ch16_0803_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "怕你胳膊上那块红。"
    "我注意到一个细节——周叙画的巡逻路线图，用的纸是气象记录纸，背面印着气压曲线，和哥哥错题集里夹的路线图是同一种纸。巧合而已，学校总务处就发这种纸。我把它记进右栏，后面画了个问号。"
    "方远把巡逻通知和焊锁的事对到了一起。他把对讲机拿到窗边，拧开，对着空频道说了一句“测试”。"
    voice "voice/ch16/ch16_0804_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "测试，测试。"
    "对讲机里回来一句陌生的声音：收到。方远把音量拧小，回头看向我。"
    voice "voice/ch16/ch16_0805_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这频不是我们的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那是谁的？"
    voice "voice/ch16/ch16_0807_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不知道。但他说了“收到”。"
    "方远把这句话记在纸上，写完把纸对着灯照了一下，像在确认墨迹干没干。"
    voice "voice/ch16/ch16_0808_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "焊锁的焊渣没人扫——施工急。巡逻通知贴出来的当天，旧校舍后门的监控报修了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "报修单呢？"
    voice "voice/ch16/ch16_0810_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "电话报修，没有工单号。报修人栏空着。总务处签收。"
    "先焊门，再灭监控，再上巡逻——三件事排得像流程。谁排的流程，通知上写着名字。"
    "巡逻第二天赶上了雨。雨不大，但巡逻得提前收。"
    voice "voice/ch16/ch16_0811_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "在对讲机里说：全员撤，宋辞先走。"
    voice "voice/ch16/ch16_0812_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "为什么我先走？"
    voice "voice/ch16/ch16_0813_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "雨大，你胃受凉就麻烦。半圈走完就是全勤——这是规定，我定的。"
    voice "voice/ch16/ch16_0814_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……你这规定定得真巧。"
    voice "voice/ch16/ch16_0815_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "规矩都是为人服务的。人比规矩重要——这句话也是规定。"
    "宋辞走之前把对讲机要走了。"
    voice "voice/ch16/ch16_0816_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "路上万一有事，我总得有个能喊的东西。"
    "他把对讲机揣进帽衫兜里，走进了雨里。周叙看着他的背影，对讲机的指示灯在雨幕里一闪一闪，一直到看不见。"
    "路线图就贴在通知旁边，我站着看了三遍：巡逻线绕开了两处，活动室和旧校舍后门。旧校舍后门那一格纸面比别处光滑，被手指反复摸过，谁的手指不知道。"
    voice "voice/ch16/ch16_0817_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "在他身后出声：会长画的图。"
    "当晚方远把巡逻路线和焊锁的日期对齐，贴在机房墙上——一条时间轴，谁先谁后，墙上有数。散会后我把速写本和巡逻路线图并排放着，在灯下看了很久。管道的线条拧在一起，巡逻路线的线条绕在一起。我总觉得这两样东西在说同一件事——说什么，他说不上来；说不上来的东西，我折了左上角。"
    "折完我把两样东西分开放。速写本进柜子，路线图夹进记事本。放在一起会互相污染，数据不分篮，篮碎了蛋也没了——方远的话我记住了。"
    "巡逻第一天出了一点小状况。一个初一的翻墙出去买零食，被陈朗逮了个正着，按规矩要报学生会。陈朗把人放了，自己掏钱帮他买了零食。"
    voice "voice/ch16/ch16_0818_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "下次走正门！走正门我也装没看见！"
    "这事被周叙知道了。周叙没批评，只说了一句。"
    voice "voice/ch16/ch16_0819_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "下次报我。你的钱也是钱。"
    "陈朗挠头笑。笑完把这句也记进了训练日志——他什么都记。"
    "晚上跟周叙巡了一趟，出发前周叙发对讲机，一人一台，频道调好。"
    voice "voice/ch16/ch16_0820_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "暗语用旧的——“今晚的月亮”。圆＝安全，缺＝撤。"
    voice "voice/ch16/ch16_0821_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "圆的！老大，今晚月亮圆的！"
    voice "voice/ch16/ch16_0822_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "还没出发呢。"
    "走到旧校舍后门，周叙的手电只照了一下门缝，就往前走了。门缝里隐约有挪动东西的声音，像轮胎碾过碎石；他把手电关了三秒，再打开时声音已经没了。"
    voice "voice/ch16/ch16_0823_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "省电。"
    voice "voice/ch16/ch16_0824_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这边的路我熟，塌陷点在第三块砖。"
    "我低头看，第三块砖确实松着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道是第三块？"
    voice "voice/ch16/ch16_0826_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "上学期的巡逻队记过。档案在学生会，你可以查。"
    "他答得太顺了，顺得像提前备好的。"
    "方远把三周的巡逻路线图叠起来，对着灯照。三张纸，三条线，线条每周都在延伸，延伸的方向有一个规律——全都绕着同一片区域走。"
    voice "voice/ch16/ch16_0827_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "绕开的地方在扩大。第一周绕开旧校舍后门，第二周多绕了仓库，这周连排水沟都绕了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "绕开的地方连起来是什么？"
    voice "voice/ch16/ch16_0829_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一个区域。以旧校舍为中心，半径五十米。"
    "我把三张图钉成一叠，折了右上角。"
    voice "voice/ch16/ch16_0830_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "查完的。查出来的东西——下周告诉你。"
    "他说“下周”的时候，语气像在说一个已经到站的公交。晚自习后陈朗拽我夜跑，跑着跑着说起小满第一次打点滴，扎了三针才扎上，小满没哭，陈朗在走廊里哭了。"
    voice "voice/ch16/ch16_0831_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我没哭！汗流眼睛里了！"
    "宋辞的半圈走完，坐在花坛沿上，把本子摊开记。我凑过去看了眼他的右栏。"
    "“巡逻路线，今日新增两处：实验楼后巷、自行车棚东侧。路线每周都在长。”"
    voice "voice/ch16/ch16_0832_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "路线是人画的。画路线的人最清楚哪里没有路线。"
    "陈朗的巡逻日记被周叙退回来重写过一回，第一版三条全是吃的。"
    "“17:00，食堂，今天的糖醋排骨偏甜。”"
    "“17:20，小卖部，新进了烤肠。”“17:35，看见外卖小哥，骑得比我快。”"
    voice "voice/ch16/ch16_0833_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "重写。写看见了什么，不是吃了什么。"
    "陈朗重写之后，三条日记变成了这样：“17:00，食堂后门，货车，车牌8721。”"
    "“17:20，小卖部，有个穿运动服的人在门口站了十分钟，不买东西。”"
    "“17:35，行政楼后门，一辆车的后备箱开着，装了箱子。”周叙看完，把日记收进了自己的抽屉。"
    voice "voice/ch16/ch16_0834_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这份写得好。好到我得收着。"
    voice "voice/ch16/ch16_0835_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么收着？"
    voice "voice/ch16/ch16_0836_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "因为重要。"
    "他说完就锁了抽屉，锁抽屉的声音比平时响。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你是说——"
    voice "voice/ch16/ch16_0838_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我是说，路线长到哪里，哪里就有人不想被巡到。"
    "他把本子合上，拍了拍裤子上的灰。"
    voice "voice/ch16/ch16_0839_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "一个画路线的人，比一个查路线的人值钱。"
    "汗和泪，他分不清。我也不拆穿。巡到行政楼下，周叙在三楼窗前停了半步，抬头。灯亮着的窗户，他数了一遍才走。数窗户的人在数什么——我没问。"
    "宋辞的半圈巡逻走得最慢。走到花坛沿他就坐下了，掏出本子记——他把巡逻路线也记进了本子右栏。"
    voice "voice/ch16/ch16_0840_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "路线也是账。哪天路线改了，就是有人想让路线改。"
    "他把路线账记了三周。三周的巡逻图他都留了底，新的和旧的放在一起。"
    voice "voice/ch16/ch16_0841_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "路线每周都在长。长出来的部分，都绕开同一个地方。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你也看出来了。"
    voice "voice/ch16/ch16_0843_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我不用看。我抄了三周。"
    "他顿了顿，翻着本子接着往下说。"
    voice "voice/ch16/ch16_0844_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "抄东西的人最清楚，抄到第三个星期，抄的不是内容了——是抄的人的习惯。"
    "巡逻收队前，周叙在对讲机里点名，一人一个字：到。点到宋辞，他多等了三秒。收队前宋辞把对讲机还了，走到操场边上又停住，往回走了两步，重走了一遍多绕的那段路，走完冲空气点了下头。"
    voice "voice/ch16/ch16_0845_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "今天的账，平了。"
    "他对“账平”的要求很严：多绕一米不行，少绕一米也不行。走出来的路线和本子上记的路线，一寸都不差。"
    "巡逻到保安亭，值班室里换了个新面孔。排班表翻开着，临时工那一栏被红笔圈掉了，旁边写着：离职，已批。批注人一栏的名字，我没看清，人就走到了光圈外面。"
    "收队的时候，五个人在操场中间坐了一会儿，没人说散。陈朗躺在跑道上看天，宋辞记本子，方远对着月亮记坐标，我数教学楼的灯，周叙看表。看了三分钟表，周叙说：回吧。"
    "陈朗躺着没动，开口时还赖在跑道上。"
    voice "voice/ch16/ch16_0846_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "再坐一会儿。我腿不酸。"
    voice "voice/ch16/ch16_0847_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "腿不酸，明天也上课。"
    voice "voice/ch16/ch16_0848_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "上课哪有这个好。"
    "他把袖章从胳膊上摘下来，叠成方块，放进兜里。"
    voice "voice/ch16/ch16_0849_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "明天还戴。"
    "五个人站起来，拍拍裤子，各走各的。但走到操场边上，五个人又不约而同地回头看了一眼：看台上空着，跑道上空着，月亮挂在正上方，圆的。"
    "——林默的记事本：11月24日。焊门→灭监控→上巡逻，三件事排成流程，落款是同一支笔。巡逻路线用气象记录纸——和哥的图同款，巧合打问号。巡逻线漏两处，后门那格纸面被摸得光滑。对讲机暗语：“今晚的月亮”。后门手电只照一下，门缝里有轮胎声。塌陷点，第三块砖。他在三楼数灯。排班表临时工那栏被圈掉：离职，已批。"
    menu:
        "跟周叙巡完全程":
            $ know_zhou_route_live = 1
            jump ch17
        "抄下巡逻路线图":
            $ know_patrol_gap = 1
            $ item_patrol_map = 1
            jump ch17
        "陪陈朗夜跑一趟":
            $ know_chen_payday = 1
            jump ch17
        "帮方远装分析软件":
            $ know_fang_crow = 1
            jump ch17

label sc_3a14f05e_CH17____:
    label ch17:  # 📍 标记点
        $ vn3_unlock_chapter("ch17")  # [vn3-progress] 章节解锁 ch17
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg cafeteria_day")  # [vn3-wire]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    $ item_napkin_map = 1
    $ know_song_sees = 1
    "自习课上，一张草稿纸条从斜后方传过来，路过三张桌子，最后落在我桌上。"
    "“校长又叫你？带的绿瓶水是敬校长还是毒校长？”"
    "落款画了一只叼着烟的鹰。我把纸条折起来收好，他没笑，但把纸条留下了——同学的玩笑也是一种消息：全班都知道他今天要被叫走。"
    "纸条传过来的时候，后排的陈朗正趴着睡觉，脸压在胳膊上，嘴角有一点口水。宋辞用铅笔尾戳了他一下，他翻了个身，嘟囔了一句“再跑一圈”。消息走得比人快，他到校长室之前，走廊里的人已经都让开了。"
    "班主任在楼梯口把通知递给我。通知是打印的，没盖章。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不盖章？"
    voice "voice/ch17/ch17_0851_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "口头通知，不用章。"
    "我把“不用章”记进右栏。纸上有章是正式，没章是随时可以不算。被叫去校长室的路上，我碰见了周叙。"
    voice "voice/ch17/ch17_0852_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "校长今天心情不好。中午的会开超了四十分钟，出来的时候袖扣都没扣正。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连袖扣都看？"
    voice "voice/ch17/ch17_0854_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "看人先看手。他袖扣扣不正，就是心里有事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那我去还是不去？"
    voice "voice/ch17/ch17_0856_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "去。他叫你去，不去更麻烦。说话慢一点，别抢——他讨厌被人抢话。"
    "他说完把我的领子理了一下，理得很自然，像做过很多次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你给别人理过？"
    voice "voice/ch17/ch17_0858_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "给镜子理过。"
    "校长办公室的门开着一条缝。贺明远的袖扣在灯下闪光，爪尖在桌面上敲。窗帘是新换的，遮光，朝走廊的那扇窗却拉着一半——留一条缝，看走廊。桌上立着一张全校教师的合影，他自己站在正中间，其他人都在边上。桌角的茶杯挂着茶垢，一口没喝，他把杯子转了半圈，让缺口对着门口。照片背面的组织图他没细看，只记得最上面那一栏的落款，章比校长的那枚还旧。"
    "桌上还有一本台历，某一天的格子上画了个红圈。红圈圈在哪一天，我看不清，但红圈旁边的字很小，他认出两个——“交”和“清”。"
    voice "voice/ch17/ch17_0859_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "坐。听说你们对学生会的事很热心。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "失踪案——"
    voice "voice/ch17/ch17_0861_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "学校会处理。你们还小，把精力放在学习上。这句话我说第二遍，就是提醒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第一遍在哪？"
    voice "voice/ch17/ch17_0863_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你转学第二周，操场。我在你背后说过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我没听见。"
    voice "voice/ch17/ch17_0865_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你没听见，不代表我没说。"
    "他从抽屉里抽出一张处分单，推到桌角，没签字。"
    voice "voice/ch17/ch17_0866_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "签不签，看你们十一月的表现。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "十一月快过完了。"
    voice "voice/ch17/ch17_0868_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "那就看十二月。"
    "他笑了一下，翎羽底下的眼睛没笑。"
    voice "voice/ch17/ch17_0869_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "许闻和李砚——"
    "听到这两个名字，我抬起头。"
    voice "voice/ch17/ch17_0870_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你叫他们的名字，很熟。转学生第三个月，比教导主任还清楚名单。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我记性好。"
    voice "voice/ch17/ch17_0872_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "记性好的孩子，累。"
    "他说这话的时候，爪子停了一下，停在台历边上，压着红圈的边缘。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "校长，红圈是哪天？"
    voice "voice/ch17/ch17_0874_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "冬至。学校要清一批东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "清什么？"
    voice "voice/ch17/ch17_0876_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "旧账。"
    "他把台历合上，合得不重，但把红圈压在了底下。"
    voice "voice/ch17/ch17_0877_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你们那个会长，是我看着长大的。"
    "这句话说得很顺——像已经说了很多年。出门前，他又补了一句。"
    voice "voice/ch17/ch17_0878_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "以后进来先敲门。你今天没敲。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "门开着。"
    voice "voice/ch17/ch17_0880_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "开着也要敲。规矩。"
    "我退出去，把门带上。带上之前，他看了一眼台历，红圈被压住了，只露出一点红边。下楼的时候，他只踩单数台阶，一、三、五、七；到最后一阶是双数，他跨了两阶，落地的时候脚踝歪了一下，他把手插回兜里，继续下楼。"
    "配餐间在行政楼一层，门半开，走廊没人。驼背保安从里面出来，和我擦肩，一样东西塞进了他的袖口。餐巾纸，配餐间的餐巾，上面画着线：活动室，配餐间，围墙缺口，缺口处画了个小叉。路线画得歪歪扭扭，那笔迹在贺卡上见过；左手写的，横画上挑。"
    $ vn3_focus("linmo")  # [vn3-cg] cg10 期间不登台、不出名牌
    $ vn3_show_cg("cg10")  # [vn3-cg] cg10
    $ persistent.vn3_cg.add("cg10")  # [vn3-cg] cg10
    "餐巾纸皱成一团，摊开后纸上三条蓝线，箭头一路拐到围墙缺口，缺口上打了个叉。"
    "他手指压着纸边，表链从袖口露出来，蹭过桌角那只酱油瓶。"
    "折法是三折内翻——压边，不露字。我没见过这种折法，手却记得住这个动作。我照着折了一遍：三折，内翻，压边，手指记得住，脑子记不住。我站在走廊里把手翻过来看，手掌上有两道旧痕，位置正好对着折痕——这种折法，身体学过。"
    $ vn3_hide_cg("cg10")  # [vn3-cg] cg10
    "配餐间的阿姨端着一盆剩菜出来，看见我站着，顺手把门推开一点。"
    "阿姨：找谁？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不找谁，路过。"
    "阿姨：不找就快走。这层楼不让停。"
    "她说完又回头看了一眼，压低声音。"
    "阿姨：刚才那人，天天来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "来干什么？"
    "阿姨：拿餐巾。一天三张，不多拿。他说他手脏。"
    "我把餐巾纸收进记事本最里层——和哥哥的贺卡、父亲的明信片，同一层。家里人的纸，都在一层，我没想过为什么这么放，手放的。走廊尽头的灯下，驼背保安又出现了一次，这次没有东西塞过来，他的手指在袖口外敲了两下——嗒，嗒，节奏很清楚，不像习惯。"
    "我没看懂这个信号，把“敲两下”写进右栏，后面画了个问号。有些信号现在看不懂，看不懂的信号比看得懂的更值钱——它还没被解释过。"
    "回宿舍的路上，宋辞在操场边的路灯下等我。"
    voice "voice/ch17/ch17_0883_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他约你了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "嗯，他把我叫去办公室了。"
    voice "voice/ch17/ch17_0885_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他说了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说了。说了的都轻。"
    voice "voice/ch17/ch17_0887_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "说出来的都轻。重的那部分，他自己背。"
    "宋辞盯着我看了一眼，才接话。"
    voice "voice/ch17/ch17_0888_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你今天的话比平时少。少的话要省着用，关键时候才说得响。"
    "两人并排走了一段，宋辞忽然开口。"
    voice "voice/ch17/ch17_0889_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我今天听到三个人的三个面。校长的面、保安的面、我的面。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记哪面？"
    voice "voice/ch17/ch17_0891_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "都记。三面都记的人，才会有一天知道三面拼起来是什么。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "拼起来是什么？"
    voice "voice/ch17/ch17_0893_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "拼起来的时候你就知道了。我说出来，就不是拼了。"
    $ vn3_stage_reset()  # [vn3-wire]
    $ vn3_scene("bg dorm_room_night")  # [vn3-wire]
    "回到宿舍，我把右栏誊清之后，多写了三行。"
    "“校长面：红章三枚，私章占半格。”“保安面：手指敲两下，节奏是信号。”“宋辞面：看不见的手，看见的纸。”"
    "三行写完，他把本子竖起来晃了晃——宋辞教的，字要站得住。三行都站住了，他把本子放平，看着它们躺下；躺下的字也是站着的字，躺下只是换了个方向活着。"
    "第二天中午，宋辞从校医室出来，两个人在操场边碰上。"
    voice "voice/ch17/ch17_0894_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "登记本上有一栏被订书针钉住了。订书针两行，眼距一样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "和行政楼后门那本一样？"
    voice "voice/ch17/ch17_0896_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "一样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "谁钉的？"
    voice "voice/ch17/ch17_0898_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "钉的人不想让人翻。翻不了的那一页，写的一定是最要紧的东西。"
    "他把一张复印件折成四折，塞给我。"
    voice "voice/ch17/ch17_0899_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我写的不是预言。是我看见过的东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么意思？"
    voice "voice/ch17/ch17_0901_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "字面意思。别让第三个人听见。"
    "说完他转身进了校医室。这一次，他让护士登了记。登记本推过来，他一笔一笔填，我瞥见前面几页——有一栏被订书针钉住了。"
    "护士翻着本子嘀咕：又来了。胃疼不等人，药也不等人。"
    "护士：单子压好，下次胃疼别硬扛。"
    voice "voice/ch17/ch17_0903_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我练过。"
    "写完他把那一页复印了一份。一份交护士，一份自己收。"
    voice "voice/ch17/ch17_0904_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两个篮子，装同一种蛋。"
    "校医室的灯比走廊亮。他出来的时候手里多了一沓纸——缴费单、挂号单、复印件。"
    voice "voice/ch17/ch17_0905_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你的一份。万一我出事，你手里有纸。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你要出什么事？"
    voice "voice/ch17/ch17_0907_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不知道。所以才提前发。"
    "他把剩下的那折放回兜里，拍了拍。"
    voice "voice/ch17/ch17_0908_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我的口袋快成档案室了。方远听了会高兴——他一直想拉我入伙。"
    "第二天中午的食堂，餐盘旁边多了一只梨。冰的。"
    voice "voice/ch17/ch17_0909_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "梨润喉。你嗓子哑了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道我哑了？"
    voice "voice/ch17/ch17_0911_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你上课发言了。你的声音从二楼传到一楼。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你在一楼？"
    voice "voice/ch17/ch17_0913_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我路过。路过的人听得见二楼。"
    "他把梨放下就走了。我捏着那只梨，凉的。一只梨的送达时间，比任何解释都快——他的耳朵在一楼，眼睛在三楼。我在右栏写：他的耳朵在一楼，眼睛在三楼。二楼和一楼之间，他用自己的腿。"
    "晚饭时陈朗端着盘子挤过来，坐下就问。"
    voice "voice/ch17/ch17_0915_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "校长室，他打你了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没打，他手都没抬。"
    voice "voice/ch17/ch17_0917_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "骂了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没骂，话说得很客气。"
    voice "voice/ch17/ch17_0919_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那他干什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "请我坐。"
    voice "voice/ch17/ch17_0921_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……请坐比骂人吓人。"
    "他把碗里的鸡腿夹到我盘里，夹完自己盯着看了两秒。"
    voice "voice/ch17/ch17_0922_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我刚才是不是有点舍不得？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "有一点，你自己都舍不得。"
    voice "voice/ch17/ch17_0924_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你吃快点。别看它。"
    "教学楼一层的公告栏换了新通知：“校园安全月，十二月起，晚自习后禁止在操场逗留。”落款是督查组，盖了章，章很新。宋辞站在通知前看了很久。"
    voice "voice/ch17/ch17_0925_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "上个月的通知没盖章。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这次盖了。"
    voice "voice/ch17/ch17_0927_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "盖了章的东西，是要执行的。没盖章的，是给人看的。"
    "我把两张通知的日期抄进右栏：11月10日，无章；12月1日，有章。章从无到有，中间隔了二十一天。"
    menu:
        "追出去问保安":
            $ know_guard_scent = 1
            jump ch18
        "拿字迹对哥哥的贺卡":
            $ know_handwriting_seed = 1
            jump ch18
        "把餐巾纸给周叙看":
            $ know_zhou_odd = 1
            jump ch18
        "照图走到缺口":
            $ know_back_gate = 1
            jump ch18

label sc_bda13e9_CH18____:
    label ch18:  # 📍 标记点
        $ vn3_unlock_chapter("ch18")  # [vn3-progress] 章节解锁 ch18
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg dorm_room_night")  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    "机房夜之前，五个人各自过着自己的夜。陈朗在被窝里练转笔，转一下，摸一下鼻子，再转，被子掀起一角透出手机的光，他在看一只掉漆的笔帽。宋辞在宿舍走廊的灯下吞了第三片药，就着水龙头的水，咽下去之后对着水龙头又站了十秒。方远提前两小时到机房做备份演练——同一份文件备了四遍，删了三遍，留一遍，留下来的那遍他打开检查了三次。"
    "周叙到得最早，到的时候手里多了一样东西——台历。台历忘在学生会了，他提前来取；取台历的人，翻台历翻得比谁都勤。十点差十分，保洁阿姨推着车上来，车上两瓶水。"
    "阿姨：又是你们几个。喝水，别喝自来水，机房的龙头是凉的。"
    voice "voice/ch18/ch18_0928_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿姨你怎么知道我们在这儿？"
    "阿姨：我扫了八年地。哪个屋晚上亮灯，我比校长清楚。"
    "她把两瓶水搁在桌上，临走又回过头来嘱咐。"
    "阿姨：走的时候把门给我带上。这门一开一夜，我早上五点来，里面跟冰窖一样。"
    voice "voice/ch18/ch18_0929_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "保证带上！"
    "凌晨的机房，暖气管在墙角嗡嗡响，像一群不知疲倦的甲虫。五个人到齐的方式各不相同：周叙先到，坐在正对门的位置；陈朗是从床上爬起来的，头发压出一道沟，鞋带一长一短；宋辞最后到，进门先扫了一圈人数——他数人。"
    "方远把屏幕转过来，文件夹名字四个字，叫灯下黑。文档头一行：利用最信任的人作为眼线。投屏的时候，我瞥见了文件夹的属性。"
    "创建日期：2021年9月1日。开学第一天。一个在开学第一天就建好的文件夹，名字叫“灯下黑”，计划比失踪早两年——早两年的人，在想什么？方远没有看这个日期，林默把它抄进右栏，后面画了个问号。问号旁边，他想给宋辞留个位置——宋辞的问号画得比他圆。"
    "往下是一列缩写，混在排班里一样平常：Z.Z.H.，C.L.，S.C.，L.C.。每个后面跟着日期和“已核对”。"
    voice "voice/ch18/ch18_0930_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这是人名？"
    voice "voice/ch18/ch18_0931_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "姓的拼音首字母，加名的拼音首字母。本校档案的标准格式。"
    "他把四个缩写按出现频率排了序，接着把次数报了出来。"
    voice "voice/ch18/ch18_0932_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "Z.Z.H.，十七次。L.C.，九次。C.L.，三次。S.C.，一次。越靠前的，被核对得越勤。"
    "他把“L.C.”单独调出来，旁边弹出一个更旧的档案页。"
    voice "voice/ch18/ch18_0933_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "三字母连写，2021年的旧格式。这一条是老名单留下的，比我查案早两年。"
    "宋辞盯着那个缩写看了很久，陈朗忽然凑到他旁边。"
    voice "voice/ch18/ch18_0934_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "C.L.……是我？"
    "他把那三个字母写在自己手心，攥住。"
    voice "voice/ch18/ch18_0935_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "是我又怎样！我没做过坏事！"
    voice "voice/ch18/ch18_0936_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我知道你没做过。"
    voice "voice/ch18/ch18_0937_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你要是查到我头上，先告诉我一声，我帮你打人！"
    voice "voice/ch18/ch18_0938_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……好。"
    "机房里没人笑。宋辞按着胃，把每个字母看了两遍。看到“L.C.”的时候，他的笔停了。宋辞的笔停过两次：第一次停在“Z.Z.H.”上，第二次停在“L.C.”上。停在 L.C. 上的那次，他在旁边画了个圈，圈里写了个“？”，写完用笔帽把“？”遮住了——遮得很自然，像笔帽本来就该放在那儿。他是五个人里最早意识到 L.C. 不是学生的人，他没说。"
    voice "voice/ch18/ch18_0940_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "Z.Z.H.是谁？"
    voice "voice/ch18/ch18_0941_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不猜。猜了就先入为主。"
    "宋辞在本子上写了个问号。问号旁边，他把四个缩写各画了一个圈——圈得很圆，圆得刻意。"
    voice "voice/ch18/ch18_0942_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我们中间不可能有内鬼。这个计划，说的可能是别的组织，别的学校。"
    voice "voice/ch18/ch18_0943_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "缩写是本校的格式。"
    voice "voice/ch18/ch18_0944_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那就由我来查。你们别打草惊蛇——交给我。"
    "他伸手去拿那台电脑，伸手之前在裤缝上擦了一下手，手心有汗，我看见了。方远的羽毛全立了起来，人却没动。周叙说话的时候看了宋辞一眼，宋辞低着头，没接那个眼神。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "交给你之后呢？"
    voice "voice/ch18/ch18_0946_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "之后就是之后。你们别管之后。"
    "这句话留了一半，我没再推。他看着那只手，手很稳，稳得不像话——只有擦裤缝那一下不稳。"
    "陈朗忽然站起来，椅子腿在地上刮出一声。"
    voice "voice/ch18/ch18_0947_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "等一下！老大，你说“不可能有内鬼”，那这个计划是谁写的？"
    voice "voice/ch18/ch18_0948_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不知道。"
    voice "voice/ch18/ch18_0949_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不知道你也敢拿着走？"
    voice "voice/ch18/ch18_0950_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "正因为不知道，才要拿。"
    "陈朗坐下了，坐下之前看了我一眼。那一眼里没话，只有“你听懂了吗”。散会前，宋辞把四个缩写抄在本子上，抄在最后一页的前一页，合上本子时压了压封皮，像把什么东西封了进去。方远把同一串缩写存了三处。两个人的保险，一个在纸上，一个在数据里。"
    if flag_fang_hides_ip:
            "方远把013号的截图又存了一份。“IP的事，还在。”"
    if flag_fang_guard_note:
            "方远调过11月8日晚的监控——那一段，恰好是坏的。"
    if flag_fang_venue:
            "方远报出了焊锁的型号：“市面最普通的一种。买得起的人很多。”"
    "散会的时候，方远做了最后一件事——备份。备份用了四分钟，四分钟里没人说话，只有键盘声。备份完，陈朗问他第四份藏在哪。"
    voice "voice/ch18/ch18_0951_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "第四份在……算了，你们别问。"
    voice "voice/ch18/ch18_0952_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么说到一半不说了！"
    voice "voice/ch18/ch18_0953_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说到一半的藏点，就不是藏点了。你们一回忆，回忆里的就是它。"
    voice "voice/ch18/ch18_0954_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "有道理。人的回忆会出卖人。"
    voice "voice/ch18/ch18_0955_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "所以我的藏点，连我自己都只记一半。"
    voice "voice/ch18/ch18_0956_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那另一半呢？"
    voice "voice/ch18/ch18_0957_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "另一半在我脚底下。我说了你们也找不到。"
    "他说完把三枚U盘分装进三个口袋：一枚进胸袋，一枚进袖袋，一枚塞进鞋帮。"
    voice "voice/ch18/ch18_0958_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你这是干什么？"
    voice "voice/ch18/ch18_0959_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "鸡蛋不分篮，篮碎了蛋也没了。"
    voice "voice/ch18/ch18_0960_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哪有把鸡蛋塞鞋里的！"
    voice "voice/ch18/ch18_0961_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "鞋是最安全的地方。没人翻别人的鞋。"
    "散会后，陈朗在后楼梯追上我，欲言又止。"
    voice "voice/ch18/ch18_0962_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，老大他最近怪怪的——"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪里怪？"
    voice "voice/ch18/ch18_0964_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "怪怪的什么，没什么。他对我挺好的，挺好的。"
    "他把后半句咽了回去，咽的动作很清楚——喉结上下动了一下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你想说什么就说。"
    voice "voice/ch18/ch18_0966_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没什么！没什么！"
    "他跑了。跑到楼梯拐角，又停下来，把鞋带重新系了一遍，系得很紧。散会前，我把019的镜像盘还给了方远。方远把它串回颈绳，编号还写019——原盘在机房，这枚是镜像，账上记019-M。"
    "临散会，宋辞忽然开口问了一句。"
    voice "voice/ch18/ch18_0967_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你这三枚，编号是多少？"
    voice "voice/ch18/ch18_0968_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "017、018、019。"
    voice "voice/ch18/ch18_0969_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "001到016呢？"
    voice "voice/ch18/ch18_0970_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "用完的，归档了。"
    voice "voice/ch18/ch18_0971_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "归档在哪儿？"
    voice "voice/ch18/ch18_0972_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一个地方。三个字，忘了。"
    "宋辞没再问，把017、018、019写进本子，写在中栏，右栏留白。"
    voice "voice/ch18/ch18_0973_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "留白是给以后填的。"
    "方远从裤兜里摸出一面小镜子，照了照自己的眼睛，照完扣下。"
    voice "voice/ch18/ch18_0974_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你照什么？"
    voice "voice/ch18/ch18_0975_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "看眼睛红不红。红了就是没睡够。"
    voice "voice/ch18/ch18_0976_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没睡够也看得出来？"
    voice "voice/ch18/ch18_0977_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "眼睛不会说谎。但会累。"
    voice "voice/ch18/ch18_0978_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你为什么帮我们查？"
    voice "voice/ch18/ch18_0979_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "因为许闻是我同学。"
    voice "voice/ch18/ch18_0980_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "就这？"
    voice "voice/ch18/ch18_0981_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "就这。数据里不需要第二个理由。"
    "散会之后，五个人各回各的路。陈朗啃着肉干走，走两步哼一句歌。宋辞在路灯下站了一分钟，把今天右栏的话又默了一遍。方远把三枚U盘挨个擦了一遍，原样挂回颈绳。周叙最后走，走之前把活动室的灯检查了三遍——第三遍是给谁查的，没人知道。"
    "我走在最后。他回头看了一眼机房的方向——灯还亮着，绿的一个，白的一个；绿的活着，白的醒着。下楼前，陈朗在楼梯口停住了。站了多久，我不知道——我只在楼上听见他站着的动静：没有脚步声，没有口哨声，什么声音都没有。然后脚步声才响起来，一级一级，比下楼的时候稳。他把该消化的消化完了才走。这是陈朗的方式——消化得慢，但消化得干净。"
    "当晚回到宿舍，方远的简报只发来一条。"
    voice "voice/ch18/ch18_0982_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "周二，操场，十一级台阶，四十分钟。谈了什么，数据不管。"
    "我看着“数据不管”四个字——这是方远第一次承认数据有管不到的地方。我把这条手抄进记事本，纸上留档，也留人。"
    "周叙回学生会补写台历。他把“12月1日：交电脑”后面添了一行小字：“他们看见了手汗。”"
    "写完，他对着灯看了很久，然后翻到下周那页——周日那格，“家宴”两个字还在。他把“家宴”划掉，在旁边写了一个字：去。划掉，再写。他和父亲的账，也记在这本台历上。周叙的台历上，从九月起，每个周日的格子都被划掉过一次，又写回去，“去”字写了十一个。十一次家宴，二十六次办公室，他在这两个数字之间活了三年。"
    "台历翻到十二月，他的笔尖在空白格上悬了悬，没写。没写，就是还没决定；没决定，就还有得选。他在学生会门口站了一会儿，手扶着门框，没推；扶门框的时候，他把手放上去，放了三次，才把门拉开。"
    "回到宿舍，我把右栏誊清了一遍。誊清就是抄一遍，抄的时候字要慢——宋辞教的，写不疼的日子，也要有人记。我抄到“账平，心就平”那一条，停了停。宋辞的账平了，我自己的账还差一笔——十个月零二十四天的那笔。"
    "我把怀表上弦八圈半，放在枕边，一秒一秒，账在走。熄灯前我数秒针，数到第五十下，睡着了。数数是方远教我的——乌鸦的睡前故事，数自己藏的东西。我数的是秒针，秒针谁都不藏。窗外的路灯透进来一线，灯下黑的地方，睡得最沉。"
    "——林默的记事本：12月1日。文件夹建在2021年9月1日，开学第一天。Z.Z.H.十七次，L.C.九次，C.L.三次，S.C.一次。L.C.是三字母旧格式，2021年的。宋辞在L.C.旁边画了圈，用笔帽遮住。周叙擦裤缝那一下。他台历上“家宴”划掉又写“去”，十一个“去”。保洁阿姨两瓶水，走时让带门。方远的“数据不管”。"
    menu:
        "让方远先备份再交":
            $ flag_fang_backup = 1
            $ know_usb = 1
            jump ch19
        "让周叙拿去查":
            $ flag_zhou_takes_pc = 1
            jump ch19
        "当着所有人一起查":
            $ flag_group_search = 1
            jump ch19
        "先带方远撤出机房":
            $ flag_fang_hidden = 1
            jump ch19

label sc_1397ead_CH19___:
    label ch19:  # 📍 标记点
        $ vn3_unlock_chapter("ch19")  # [vn3-progress] 章节解锁 ch19
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg principal_office_day", [bg_push_slow])  # [vn3-wire]
        $ vn3_bgm("lonely")  # [vn3-wire] bgm:lonely
    $ item_novel = 1
    "宋辞把自己关了三天。第一天的传闻是外卖堆积——宿管阿姨在群里问，402的外卖谁取；第二天的传闻是灯——熄灯之后他窗口还亮着，台灯的光从窗帘缝里漏出来，一条，很细；第三天的传闻是安静——室友说，他没写稿，就坐着，铅笔尾在桌上敲。"
    "第四天傍晚，我上楼。宿管在楼梯口拦住他。"
    "宿管：402的？他不出门，饭是我给端上去的。你劝劝。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "劝什么？"
    "宿管：吃饭。三天，就吃了一个苹果。苹果还是我给的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他吃药吗？"
    "宿管：吃。一天三回，我看着表吃的。这孩子把药当饭。"
    "宿舍楼道的灯坏了一半。上楼时我数了台阶——五十八级，数完他才知道自己在数。四楼走廊尽头晾着一排衣服，冻得硬，宋辞的一件帽衫挂在那儿，帽子还撑着形状，里面是空的。室友蹲在门口泡面，看见我，抬了抬下巴。"
    "室友：他今天没出来。泡面我给他留了一碗，他没动。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他几点睡的？"
    "室友：没睡。两点我起来喝水，他还在写。台灯罩了张纸，怕光漏出去。"
    "敲门之前，我在门口站了三十秒，听里面的动静——铅笔尾敲桌的声音一下一下，比平时快；他在等一个来拿东西的人。敲了三下，里面的声音停了，停了三秒，里面说：进来。"
    "门没锁。桌上摊着一摞稿纸，用长尾夹分了七份。宋辞坐在桌前，面前摆着一杯凉透的茶。本子摊开在两人中间，最后一页是空白的。"
    $ vn3_show_cg("cg11")  # [vn3-cg] cg11
    $ persistent.vn3_cg.add("cg11")  # [vn3-cg] cg11
    voice "voice/ch19/ch19_0986_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你迟到了三天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我没约。"
    voice "voice/ch19/ch19_0988_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我约了。我算好第四天会有人来敲门。来的果然是你。"
    "他把稿纸抱起来，用一块蓝布包好——包书皮的那种布，洗得发白——递给我。封面两个字：灯下黑。递过来之前，他先用袖口擦了手，擦完才碰稿纸；纸边干干净净，袖口蹭了一道灰。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你的手不脏。"
    voice "voice/ch19/ch19_0990_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "纸不管脏不脏。纸只管有没有碰过脏手。"
    "宿管阿姨在门口探了一下头。"
    "宿管：402，水房的盆是你的吧？泡了两天了。"
    voice "voice/ch19/ch19_0991_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "是我的。"
    "宿管：泡着不洗，招虫子。"
    voice "voice/ch19/ch19_0992_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "今天洗。"
    "宿管：你上回也说今天。"
    voice "voice/ch19/ch19_0993_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "上回是上回。"
    "宿管看了我一眼，又看了一眼桌上的稿子。"
    "宿管：写完再说。盆我给你端回去了。"
    voice "voice/ch19/ch19_0994_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "谢谢阿姨。"
    "宿管：别谢。你妈上回打电话，问你是不是又瘦了。我说瘦了。她在那头半天没说话。"
    voice "voice/ch19/ch19_0995_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "她说什么了？"
    "宿管：她说，让他写。写完再睡。"
    "宋辞把笔放下，把蓝布的四个角掖好，掖得对称——布包的结在正中间，像给稿子系了个领结。“黑”字写得特别重，笔画都洇开了。"
    voice "voice/ch19/ch19_0996_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "如果我不在了，你再打开。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "乌鸦嘴。你不是要出版吗？"
    voice "voice/ch19/ch19_0998_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯。所以你替我收着，别弄皱。"
    "我接过来，先掂了掂分量，再翻。页脚的页码一页不错。第五章的标题是——倒下的人。第五章只有半页，结尾一行空着，页脚两个小字：另附。"
    $ vn3_hide_cg("cg11")  # [vn3-cg] cg11
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第五章为什么不写完？"
    voice "voice/ch19/ch19_1000_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写到一半，笔没水了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "换支笔。"
    voice "voice/ch19/ch19_1002_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "换笔就要重写。我这支笔陪我从第三章写到第五章，它断在哪儿，故事就断在哪儿。"
    "这个逻辑我没接住。但宋辞说这话的时候，那支铅笔就摆在稿纸正中间，笔尾朝外——像一样被请出去的证人。我翻回第一页，把七章的标题念了一遍。"
    "“第一章 转学的第一天。第二章 失踪的人。第三章 预言。第四章 门。”"
    "“第五章 倒下的人。第六章 灯下黑。第七章 空着。”"
    voice "voice/ch19/ch19_1003_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "标题是给读者看的。读者看到第七章空着，会以为作者没写完。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那作者呢？"
    voice "voice/ch19/ch19_1005_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "作者知道空着的地方写什么。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "写什么？"
    voice "voice/ch19/ch19_1007_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写活下来的人怎么过日子。这段最难写。我没见过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "最后一页空着？"
    voice "voice/ch19/ch19_1009_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "留给结局。"
    "白页的纸，和前面的稿纸不一样厚。我对着灯看——纸纹更密，边缘有裁切的毛边，是从打印纸包装盒里拆出来的新纸。"
    voice "voice/ch19/ch19_1010_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "结局的纸要新的。前面的字是我写的，结局的字是日子写的——日子配新纸。"
    "他把那沓新纸的边角对齐，对齐了三次，第三次才满意。对齐完他从抽屉里摸出一把旧尺子，压在上面。"
    voice "voice/ch19/ch19_1011_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "压一夜。纸翘了，字就歪。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "字还没写。"
    voice "voice/ch19/ch19_1013_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "先把纸压平。等写的时候，手就顺。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么歪理。"
    voice "voice/ch19/ch19_1015_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "纸的歪理。你不写小说，你不懂。"
    "他从兜里摸出一张便签，写了三个字——“全书完”——贴在白页上，又揭下来收好。"
    voice "voice/ch19/ch19_1016_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "先备着。写完那天，直接贴。"
    "他把第一页抽出来，又塞回去。"
    voice "voice/ch19/ch19_1017_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "前面还有一页序。你别看。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch19/ch19_1019_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "序是写完以后写的。我写了一半。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "写了什么？"
    voice "voice/ch19/ch19_1021_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "有一句我删了。删了三次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "删的是哪句？"
    voice "voice/ch19/ch19_1023_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写你们的名字。名字写进小说，人会变成角色。角色是没有以后的。"
    "他把序页压回稿子最上面，压得很平。药盒放在桌角，铁皮的，里面垫了一层棉花，棉花上摆着一天的药，早中晚三排。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你把药按顿排好？"
    voice "voice/ch19/ch19_1025_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "排好了，才不会多吃。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "会多吃吗？"
    voice "voice/ch19/ch19_1027_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "疼得厉害的时候会。排好的药，看得见数。看得见就不会。"
    "他说这话的时候在笑。手一直按着胃，按的次数比翻页多。递稿子的时候，手抖了一下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你最近吃了多少片药？"
    voice "voice/ch19/ch19_1029_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "数它做什么。我又不写它。"
    "我数了药瓶里剩的片数，和上周记的对比——三天少了九片。一天三片，加量了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……宋辞。"
    voice "voice/ch19/ch19_1031_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "结局会写什么？"
    voice "voice/ch19/ch19_1033_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "写你们都活着。"
    "他端着那口气停了顿，才又说下去。"
    voice "voice/ch19/ch19_1034_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "就这一条，我改了很多稿。"
    "他把保存方式一条条交代：防潮，竖放，别贴着热的东西，别借人，扫描件每周同步一次。"
    voice "voice/ch19/ch19_1035_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "纸怕三样东西——水、油、人。前两样你防得住，第三样，看人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你防的人是谁？"
    voice "voice/ch19/ch19_1037_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不是我防谁。是纸防谁。纸不会挑，人会。"
    "五条保存方式，他是一条一条数着说的。数完伸出手，五指张开。"
    voice "voice/ch19/ch19_1038_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "五条。你复述一遍。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "防潮，竖放，别贴热的，别借人，每周同步。"
    voice "voice/ch19/ch19_1040_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "少一条。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没少，五条都在。"
    voice "voice/ch19/ch19_1042_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "少的是第六条。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第六条是什么？"
    voice "voice/ch19/ch19_1044_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "第六条没写出来。写出来的都会被看见——看见的人就知道纸有多重要。"
    "第六条留在他肚子里。我没再问。有些保险，保单上不写字。他把挂号单从兜里抽出来给我看，医务室的登记，日期一排，三天三张。"
    voice "voice/ch19/ch19_1045_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "上周三张，这周三张。你别学我。但你记住这个格式——纸上的事，才查得到。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你这是把病也记成账。"
    voice "voice/ch19/ch19_1047_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "病不记账，病就记我。"
    "他说完把挂号单收回去，压在稿纸底下，压得很平。我把小说抱出门的时候，在走廊里撞见了周叙。周叙手里抱着一摞活动室要用的台历，看见我怀里的稿纸，脚步顿了顿。"
    voice "voice/ch19/ch19_1048_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他怎么样了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在写，门还关着。"
    voice "voice/ch19/ch19_1050_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "写什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不知道。他说写完才给看。"
    "周叙沉默了两秒，台历在他怀里滑了一下，他重新抱好。"
    voice "voice/ch19/ch19_1052_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "替我问句好。"
    "他说完就走，走到走廊拐角又停下，没回头。"
    voice "voice/ch19/ch19_1053_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他那个胃，别让他吃凉的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你跟他说。"
    voice "voice/ch19/ch19_1055_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我说不出口。"
    "他走了。台历的一角从他怀里露出来，十二月那页折了一道。我看见他在拐角数走廊的窗户——一扇一扇地数，数到第七扇，才下楼。七扇窗，七章，数完他才走，走得比刚才慢。"
    "楼下传来声音。陈朗拎着两袋面，被宿管拦在楼梯口。"
    voice "voice/ch19/ch19_1056_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我给402送面！他三天没吃饭！"
    "宿管：登记。"
    voice "voice/ch19/ch19_1057_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "送面也要登记？"
    "宿管：夜里上楼都要登记。"
    "陈朗蹲在登记本前写名字，写完把面举起来给宿管看。"
    voice "voice/ch19/ch19_1058_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "两袋。一袋辣的一袋不辣的。他胃不好，不辣的是给他的。"
    "宿管：辣的呢？"
    voice "voice/ch19/ch19_1059_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "辣的也是给他的。他爱吃辣。"
    "宿管：胃不好还吃辣？"
    voice "voice/ch19/ch19_1060_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他说吃辣的时候疼得明白。疼得明白比疼得糊涂好。"
    "宿管看了我两秒，把笔递过去。"
    "宿管：把楼号也写上。"
    "回宿舍的路上，我把小说抱得很紧。纸不重，十二月的晚风把纸角吹得一颤一颤，他把小说换到怀里那一侧，用外套的领口挡住风。方远的简报适时地来了一条。"
    voice "voice/ch19/ch19_1061_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "今晚风五级。纸制品建议贴身携带。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连风都算。"
    voice "voice/ch19/ch19_1063_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据里没有风。数据外有。数据外的部分，你自己算。"
    voice "voice/ch19/ch19_1064_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "016号。你这本，是016。"
    if flag_song_home:
            "他把稿子递过来时补了一句：“上次你送我回去。这次换我托付你。”"
    "风把帽衫的带子吹起来。宋辞倚在门口，朝这边挥了一下手，幅度很小，像怕惊着谁。"
    voice "voice/ch19/ch19_1065_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别告诉他们。我知道我在疼，他们知道了，会耽误计划。"
    voice "voice/ch19/ch19_1066_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "如果结局是好的，白页就写三个字——“全书完”。够了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "要是结局不好呢？"
    voice "voice/ch19/ch19_1068_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就空着。空着的纸，谁都能接着写。"
    "第二天早上，宿管在楼道口看见我，问了一句。"
    "宿管：他昨晚吃了半碗面。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "辣的还是不辣的？"
    "宿管：不辣的。辣的留着，说等写完那章再吃。"
    menu:
        "收下替他保管":
            $ item_novel_kept = 1
        "追问“看见过的东西”":
            $ know_novel = 1
        "陪他去医院挂号":
            $ know_song_ulcer = 1
        "把稿子给方远扫描":
            $ item_novel_fang = 1
    menu:
        "替宋辞请了三天假":
            $ rel_song += 1
            "他听完只说：“理由写的是胃病。挺准。”"
            jump ch20
        "帮周叙布置考场":
            $ rel_zhou += 1
            "他把最沉的一摞卷子搬走了：“会长留点力气。”"
            jump ch20
        "帮陈朗给小满寄药":
            $ rel_chen += 1
            "他在快递单寄件人栏写了我俩的名字，笑得很傻。"
            jump ch20
        "陪方远守一夜机房":
            $ rel_fang += 1
            "天亮他把外套扔给我：“数据活着，人也活着。”"
            jump ch20

label sc_34b2e45e_CH20______:
    label ch20:  # 📍 标记点
        $ vn3_unlock_chapter("ch20")  # [vn3-progress] 章节解锁 ch20
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg lab_room_night")  # [vn3-wire]
        $ vn3_bgm("night")  # [vn3-wire] bgm:night
    $ item_friday_note = 1
    $ item_detonator_box = 1
    "我开始记菜单，是从一只没洗干净的盘子开始的。这一页从中午记起，比上一章早了半天。周二中午，周叙的餐盘上有一粒米，就一粒，他吃完了；第二天，盘子干净得反光；第三天，又是三菜。"
    "我把菜单记在记事本上，排成一行：周二，溜肉段、地三鲜。周三，清蒸鲈鱼。周四，红烧狮子头。周五，——"
    "连坐姿他也记：周叙吃饭永远靠墙坐，面向门。面对门的人，随时准备走。主任端着盘子从旁边过，盘子里两块豆腐，切得方方正正。"
    voice "voice/ch20/ch20_1070_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "主任，豆腐还切这么齐？"
    "主任：习惯了。被子叠豆腐块，豆腐也切豆腐块。"
    voice "voice/ch20/ch20_1071_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那吃饭呢？"
    "主任：吃饭也按块吃。一块一口，不许多。"
    "他把两块豆腐吃完，盘子擦干净，站起来。"
    "主任：你们那桌，谁把米粒剩在盘子里了？"
    voice "voice/ch20/ch20_1072_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我。"
    "主任：下回吃完。粮食不记账，可惜。"
    voice "voice/ch20/ch20_1073_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "记住了。"
    "主任走了两步，回头补了一句：豆腐切齐不难，难的是天天切齐。"
    "周二记菜单的时候宋辞坐旁边，扫了一眼就懂了。"
    voice "voice/ch20/ch20_1074_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "首字。你把首字连起来念。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "溜、清、红——"
    voice "voice/ch20/ch20_1076_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不成句。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不成句。"
    voice "voice/ch20/ch20_1078_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就两种可能。一，密码不止一层。二，你想多了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你信哪种？"
    voice "voice/ch20/ch20_1080_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我信纸。菜会凉，纸不会。"
    "周三中午，宋辞没来食堂。我问了同桌——宋辞胃疼，在宿舍躺着，第四回和第五回之间，又多了一回。胃疼的日子他不出门，出门的日子他尽量不疼。他在用自己的方式排班——像排一本小说的章节，疼的和写的错开。"
    "周三，方远从食堂路过，看见我在写，凑过来看了一眼。"
    voice "voice/ch20/ch20_1081_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你连这个都记？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "嗯，菜单也记。"
    voice "voice/ch20/ch20_1083_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……好习惯。"
    "他没多说。但当晚，我的记事本里多了一张方远塞的纸条：食堂本周进货单，我拍的。周三鲈鱼，进货量翻倍。进货量翻倍。周四红烧狮子头那顿，我盯着周叙看了整顿饭。周叙吃得比往常慢——每口都嚼够数才咽，像在拖时间。"
    "食堂阿姨收档的时候，看见周叙还坐着，走过来把抹布往桌上一搭。"
    "阿姨：你妈上回带的那罐辣酱，还有吗？"
    voice "voice/ch20/ch20_1084_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "吃完了。"
    "阿姨：她上次来，站在门口没进来。我说进来坐，她说怕耽误你。"
    voice "voice/ch20/ch20_1085_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……嗯。"
    "阿姨：你妈那人，站门口也要把鞋上的土蹭干净。你随她。"
    "她把抹布收了，走了两步又回头。"
    "阿姨：周五的鱼我给你留一块。别看别人吃什么，看自己碗里。"
    voice "voice/ch20/ch20_1086_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "谢谢阿姨。"
    "阿姨：谢什么。你妈给过钱的。"
    "周叙的手指在桌沿上敲了一下，没敲第二下。周五那一栏记不下去了，周叙那天没在食堂出现，破折号空着。周五中午，他的餐盘底下压着一张纸条，字迹工整，不是左手字。"
    "纸是从便签本上撕的，撕口齐得像裁的——第二页的印子还在下面，说明本子里还有整本。字的笔画间带着顿挫——打印体的顿挫，手抄的，照着打印的字抄的。"
    "周五别去旧校舍。他把纸条拿给周叙看。周叙笑了笑。"
    voice "voice/ch20/ch20_1087_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我在帮食堂阿姨试新菜名。你太敏感了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那这张纸条呢？"
    voice "voice/ch20/ch20_1089_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……嗯，这张是阿姨写的。她看你总剩菜。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "阿姨知道我不剩菜。"
    voice "voice/ch20/ch20_1091_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那可能是我记错了。"
    "他笑了笑，把纸条推回来，推得很轻。推回来的时候，他把纸条转了个方向，正面朝上，方便我看。一个推纸条的动作，都带着服务精神。可服务得越周到的人，藏的东西越深——周叙的周到是十八年练出来的，练到连推纸条的角度都有讲究。"
    "我把纸条按原样收好，正面朝上。推回来的时候，纸条的角被他的拇指压出一道月牙印，印子很新。我把两种纸条并排看：餐盘下的纸条抄打印体，周叙推回来的留着指印月牙，一软一硬，同一个时间点，同一批纸。纸条收进记事本，陈朗的字条也收进记事本，和这一页并排——周五的两个约定，一边一个。"
    "宋辞在活动室看那张纸条，看了三分钟。"
    voice "voice/ch20/ch20_1093_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这纸是从便签本上撕的。撕口齐——撕的人先把纸压平了再撕。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说明什么？"
    voice "voice/ch20/ch20_1095_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "说明他不常撕纸。常撕的人，撕口是毛的。"
    voice "voice/ch20/ch20_1096_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "字是照打印体抄的。抄的人练过字，但练的不是这种字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这字是谁的？"
    voice "voice/ch20/ch20_1098_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不知道。但抄的人知道我们会认笔迹。"
    "他把纸条举到灯下，纸背透出第二页的压痕。"
    voice "voice/ch20/ch20_1099_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "压痕是上一页写的字。上一页写了什么，这页就记着什么。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "能看出来？"
    voice "voice/ch20/ch20_1101_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "看不出。压痕太浅。但压痕的位置在左上——上一页写的是开头。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "开头是什么？"
    voice "voice/ch20/ch20_1103_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不知道。所以我把这张纸折了左上角。没查完，不敢折右上。"
    "纸条上的字照打印体抄——抄的人不想被认出笔迹。会认笔迹的人，此刻正坐在学生会里。周五下午最后一节课是自习，我从后门溜出去。风从旧校舍方向来，带着一股淡的草酸味。我记下了，味道也是账——宋辞教过的：看不见的东西，用鼻子记。"
    "十二月的草酸味从哪来？草酸是化学品。化学品在旧校舍，就不该只有消毒水一种味道。我把“草酸”两个字写进右栏，和“消毒水”并排，两个字挨着，像两个证人站在一起。"
    "周五傍晚，我还是去了旧校舍。仓库在旧校舍背后，铁门虚掩着半边，门轴上抹了油——最近抹的，油还没干透。箱子的顶面有一层灰，侧面没有。灰是均匀的，侧面却是干净的——有人最近擦过箱子，擦箱子的布该是什么颜色。陈朗说他每次只搬，不动别的，可箱子被擦过——擦箱子的人，是管箱子的人。管理这批箱子的人，和让陈朗搬箱子的人，是不是同一个人——右栏的问号越画越多。"
    "下午四点半，器材室。陈朗来领胶带。"
    "大爷：又是你。第几趟了？"
    voice "voice/ch20/ch20_1104_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "第四趟，最后一趟。"
    "大爷提笔在登记本上写了个“4”，笔尖在纸面上顿了一下。"
    "大爷：胶带一卷够缠八个箱子。你上回领了两卷。"
    voice "voice/ch20/ch20_1105_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "箱子多。"
    "大爷：箱子多，东西也多。"
    "他把胶带推过去，推的时候看了一眼陈朗的手。"
    "大爷：你右手抖。"
    voice "voice/ch20/ch20_1106_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑累了。"
    "大爷：跑累了抖左手。右手抖，是心里有事。"
    "陈朗没接话，把胶带塞进兜里，走的时候把门带上了。大爷在后面说了一句：讲礼貌的，都不太会撒谎。"
    "仓库门口，陈朗抱着一只木箱往外走，胶带缠得整整齐齐，箱子不大，一个人搬得动。搬箱的路线他走了不止一遍——每道拐都提前侧身，胶带的缠法每次一样，是练出来的活儿。"
    voice "voice/ch20/ch20_1107_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "陈朗！"
    "陈朗手一抖，箱子砸在地上，散了。玻璃罐滚出来，两只滚出去很远，撞在墙根上，闷响，标签全撕了。一台仪器，探头连着软管。箱底还压着一个扁盒子，贴着“配电”的标签，端口一排，线全拔了。"
    voice "voice/ch20/ch20_1109_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不知道这是啥！校长让我周五搬，别的都不让碰！"
    "远处手电的光晃了一下——光来自二楼，旧校舍的二楼通风井平台。不是巡逻队的手电，巡逻队的都在学生会。两人贴着墙根蹲下，墙根的砖是凉的，凉气从裤腿往上爬。"
    "楼上的手电扫了两圈，停住。有人在平台上走动，走得很慢，鞋底擦着水泥。然后是一声拖拽——铁皮磨水泥的声音，拖了大概三步，停了。陈朗的手抓着我的袖子，抓得很紧。"
    voice "voice/ch20/ch20_1110_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……他们在搬东西。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "别出声。"
    "拖拽声又响了一次，这次往远处去了。手电的光从平台上移开，移到楼背后。两人又蹲了五分钟，蹲到腿麻。陈朗松开袖子，手心里全是汗，把我的袖口弄湿了一块。"
    "我拽着陈朗跑出缺口，砖还垫在铁丝网下。跑出缺口的时候，陈朗回手拽了一把蔷薇，抓了一手刺也没撒手——他不敢松，怕自己跑散了。跑出去两百米，陈朗蹲在路边喘。"
    voice "voice/ch20/ch20_1112_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你信我吗？阿默，你信我吗？"
    "我没答。他想起那杯五分糖的奶茶，又想起白板上的截图。陈朗把缴费单从兜里掏出来，折好，压平，再塞回去。"
    voice "voice/ch20/ch20_1113_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这是我最后一次帮他搬。搬完这次，我就去跟校长说，我不干了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他会让你不干？"
    voice "voice/ch20/ch20_1115_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……他凭什么不让。我是学生，不是他的车。"
    "他从兜里又摸出一张字条，塞给我。铅笔字，写得很用力。"
    "“周五我会再来一趟，把剩下的搬完。你别来。”"
    "陈朗把字条折成纸飞机，折到一半想起来这不是飞的时候，又展开压平，塞进袜筒。他的折法永远是纸飞机的折法——59分的卷子、成绩单、字条，全都往天上折过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你折过的东西都飞过吗？"
    voice "voice/ch20/ch20_1117_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "飞过！纸飞机没有落地的！落地的那是纸，不是飞机！"
    "这句话没有道理。但陈朗的道理都是这么长的——短的那截是道理，长的那截是他自己。他的解决方案，是把自己再送进去一次。缓过来之后，他蹲回路边，从碎玻璃里捡了两片罐子渣，用作业纸包了，塞给我。"
    voice "voice/ch20/ch20_1118_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不知道为啥，就想捡两片。你收着。"
    "我收了。纸包上写着日期。他的纸包，又多了一粒。"
    voice "voice/ch20/ch20_1119_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满的手术排到一月了。医生说不能再拖。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "钱还差多少？"
    voice "voice/ch20/ch20_1121_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "还差两万。校长说，搬完这批，先给我结一半。"
    "他顿了顿，手指在桌沿上敲了一下，又说。"
    voice "voice/ch20/ch20_1122_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不想要这一半了。拿到手，会觉得烫。"
    "回去的路上，两人在小卖部买了一个面包，掰开分。陈朗掰的一半大，把大的塞给我。小卖部老板在记账本上画了一笔。"
    "老板：陈朗，这个月第四次赊了。"
    voice "voice/ch20/ch20_1123_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "下月一起还！"
    "老板：你上次也这么说。"
    voice "voice/ch20/ch20_1124_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "上次是上次。这次是这次。"
    "我把钱付了。陈朗看了我一眼，没说话，把面包掰得更大的一块塞给我。"
    voice "voice/ch20/ch20_1125_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你跑得少，饿得快，我算过。"
    if flag_evidence_public:
            "仓库门口的挂锁是新的——箱子的事传开后，那边早有警觉。"
    menu:
        "当场把箱子掀了":
            $ flag_chen_busted = 1
            $ know_lab_box = 1
            jump ch21
        "先拍下罐子和仪器":
            $ item_box_photo = 1
            $ know_lab_box = 1
            jump ch21
        "把纸条给周叙看":
            $ flag_told_zhou_friday = 1
            jump ch21
        "把方远叫过来":
            $ flag_fang_friday = 1
            jump ch21

label sc_76789c8_CH21______:
    label ch21:  # 📍 标记点
        $ vn3_unlock_chapter("ch21")  # [vn3-progress] 章节解锁 ch21
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg activity_day")  # [vn3-wire]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    "周二白天，方远给我发了两条消息，都没回。前一天晚上，宋辞发来一条：“明天他要是喊你，先听，别先问。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "“为什么？”"
    voice "voice/ch21/ch21_1127_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "“先问的人，会把自己的答案塞进别人的话里。”"
    "第一条：今晚有事。第二条：他今天进办公室两次。晚自习要收手机，林默的手机在讲台的袋子里躺了一晚上。"
    "晚自习第二节，我在算时间：“今晚有事”是下午三点零七分发来的，离现在六小时。六小时前方远就开始准备——准备什么，准备了多少，用了几枚U盘，我不知道。我知道的是：方远的“有事”从来不是小事，上一次“有事”，机房多了一个文件夹；这一次的“有事”是什么，我没有数据，只有一怀表的等待。"
    "收手机之前，教室里有个细节。手机袋挂在讲台侧，三十二个格子，三十二个号码，我的手机进了十九号格。方远的手机不在袋子里——他从没交过。值日生每学期提一次，每次方远都说“手机是学习机”。值日生信了三次，第四次没提。规矩管老实人，老实人是大多数。"
    "晚自习第一节，陈朗从后排传了一张纸条过来：“老大今天没上课。他请假了？”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "回：“不知道。”"
    voice "voice/ch21/ch21_1129_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "又传：“他不在，我心里不踏实。”"
    "陈朗的手机交了——他手机里没秘密，交得痛快，交之前还冲袋子挥了挥手。"
    voice "voice/ch21/ch21_1130_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "十九号铺的新住户！好好伺候我们家阿默！"
    "值日生在后面喊：陈朗，你的手机在二十号！"
    voice "voice/ch21/ch21_1131_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "二十号也行！二十号吉利！"
    "出教室前，陈朗在楼梯口等着，嘴里叼着半根能量棒。"
    voice "voice/ch21/ch21_1132_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你们俩鬼鬼祟祟的干嘛去？鬼鬼祟祟！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "取东西。"
    voice "voice/ch21/ch21_1134_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "取东西我也去！"
    voice "voice/ch21/ch21_1135_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "不用。你回去睡觉。"
    voice "voice/ch21/ch21_1136_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "睡觉？出事了瞒着我？瞒着？！"
    voice "voice/ch21/ch21_1137_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "没出事。就是取东西。"
    "陈朗看看我。我没否认，也没承认。陈朗把能量棒嚼完了。"
    voice "voice/ch21/ch21_1138_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "行。你们取东西，我回去睡觉。明天谁要是说昨晚有事——我第一个不信！"
    "他跑走了，跑出去十步，又回头喊了一句。"
    voice "voice/ch21/ch21_1139_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "有事记得叫我！叫了我不信！但要叫！"
    "他不懂发生了什么，他只懂“要叫”。这个懂法，比全知全对更难得。而方远的下午，是在机房天台上过的。"
    "天台上养着两笼鸽子——后勤大叔的。方远蹲在鸽子笼背后，从下午四点蹲到六点。大叔上来喂食，看见他，愣了一下。"
    "大叔：你怎么又在这儿？"
    voice "voice/ch21/ch21_1140_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "等人。"
    "大叔：等人蹲鸽子笼？下去等。"
    voice "voice/ch21/ch21_1141_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "上面看得远。"
    "大叔把玉米撒进槽里，撒得很匀。"
    "大叔：鸽子认窝不认人。你蹲这儿，它们当你是一块石头。"
    voice "voice/ch21/ch21_1142_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那就当石头。"
    "鸽子笼里有一只鸽子在孵蛋，蛋在它身下，露出一角白。"
    voice "voice/ch21/ch21_1143_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "它在孵？"
    "大叔：孵了三天了。你别看。"
    voice "voice/ch21/ch21_1144_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "看一眼。"
    "大叔：看了它就不孵了。它怕人惦记。"
    "大叔看了我两秒，把剩下的玉米留了一小把在他脚边。"
    "大叔：喂它们。喂了就不认生了。"
    "方远没喂。玉米在他脚边放了一下午，一颗没动。他数行政楼三楼的灯：四点二十，亮了；五点十分，灭了；五点四十，又亮。第三次亮起来的时候，他把手机举起来，镜头对准三楼的门。四点二十那趟，周叙两手空空；五点四十这趟，怀里没箱子——箱子留在办公室里了。这意味着，一会儿他还要再进去一次，把它拿出来。"
    "方远把手机架在鸽子笼顶上，用一根皮筋固定了角度。然后他下天台，去食堂吃饭，吃得比平时慢。食堂阿姨给他添了一勺汤。"
    "阿姨：今天怎么慢慢吃？"
    voice "voice/ch21/ch21_1145_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "等时间。"
    "阿姨：等时间也得嚼。"
    "他嚼了，嚼到第十七下才咽。中午，方远在机房调门禁记录，屏幕上一排时间，绿色的“通过”，红色的“拒绝”。他截了一张图：三楼办公室的门，十一月通过四十七次，十二月通过九次。"
    voice "voice/ch21/ch21_1146_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "次数在减少。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "（消息）：减少说明什么？"
    voice "voice/ch21/ch21_1148_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说明他进去越来越谨慎。谨慎的人，在准备一件不能错的事。"
    "下午第二节课间，我在走廊尽头看见周叙进办公室。第一次进去，手里拿着文件夹；出来，文件夹没了。第二次进去，出来时手里多了一个纸袋，纸袋的折口折得很齐，齐得像裁出来的。我把两次的时间记下：14:52，15:40。"
    "九点，收手机的值日生离开后，方远第一个冲上去把自己的手机拿了回来——他根本没交。九点半，他把我从教室拎出来，屏幕的冷光里，他的羽毛全立着。"
    voice "voice/ch21/ch21_1150_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我下午就盯上他了。从机房天台，正好能拍行政楼三楼的门。"
    "蹲守的位置是方远选的——配电房侧面的死角，垃圾桶高过头顶。我蹲下，膝盖顶着水泥地；方远蹲在他右侧，手机横着。"
    voice "voice/ch21/ch21_1151_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "别探身。探身影子会拉长，三楼的窗帘看得见影子。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你连影子都算。"
    voice "voice/ch21/ch21_1153_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "影子不算数据。影子算常识。"
    voice "voice/ch21/ch21_1154_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我爸也这样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪样，你爸也是？"
    voice "voice/ch21/ch21_1156_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说话像下命令。我小时候以为他嗓门大就是有理。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "后来呢？"
    voice "voice/ch21/ch21_1158_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "后来我发现，嗓门大的，都在怕人听不见。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你为什么带三枚U盘？"
    voice "voice/ch21/ch21_1160_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一枚录，一枚存，一枚留着交。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "交出去？"
    voice "voice/ch21/ch21_1162_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "交出去的那枚，是给人看的。剩下两枚，是给自己留的。"
    "垃圾箱里飘上一股酸味。方远皱了皱羽毛，没动。一只流浪猫从垃圾桶后面跳下来，落地没声，看了他们一眼，走了。"
    voice "voice/ch21/ch21_1163_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "猫不叫。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "猫为什么不叫？"
    voice "voice/ch21/ch21_1165_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "它也在躲人。"
    "十点十分，巡逻队从主路过去。手电扫过垃圾桶，扫到一半停了。方远按住我的肩膀，两个人一起往下缩。手电移开，脚步声远了。"
    voice "voice/ch21/ch21_1166_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "在手心写了个数字：11。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "十一分钟？"
    voice "voice/ch21/ch21_1168_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "两趟之间，十一分钟。他们绕一圈十一分钟。"
    "两个人蹲了四十分钟，蹲到腿麻——腿麻的时候，录音响了。声音是从三楼那扇虚掩的门缝里漏出来的：先是椅子腿刮地，然后是两个人的呼吸，一重一轻。方远把手机举高了一点，高到垃圾桶的边沿正好挡住镜头。"
    voice "voice/ch21/ch21_1169_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你自己听。"
    "他把手机扣在桌上，音量推到最大。录音只有十四秒，底噪很脏。"
    voice "voice/ch21/ch21_1170_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "爸，他们快查到了，收手吧。"
    voice "voice/ch21/ch21_1171_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "收手？你是我儿子，你以为你干净？"
    "然后是铁桶翻倒的哐当声。录音断在那儿。我听完，手指在桌面上停住，停了大概三秒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "再放一遍。"
    "方远放了。第二遍，我听见了别的东西——椅子响之前，有一声很轻的吸气，吸得很长，像在攒话。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他先吸了一口气。"
    voice "voice/ch21/ch21_1174_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "人说服自己的时候会吸气。说服别人的时候不会。"
    "方远把录音的波形图投在屏幕上。"
    voice "voice/ch21/ch21_1175_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "两个波峰是人声，中间的波谷是过堂风。风是十二月的北风，录音也是十二月的。时间对。"
    "他伸手指着波形图上波谷后面的一小段。"
    voice "voice/ch21/ch21_1176_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这里，一秒半的静默。人说话之前会停——停的长度和事情的重量成正比。这半句话之前，停了一秒半。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "后半句是什么？"
    voice "voice/ch21/ch21_1178_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "录音断了。断在静默最长的位置。"
    "我接过手机重听了第三遍。第三遍他听到了第六秒有个吞咽声——很轻，像有人咽了一次口水。"
    voice "voice/ch21/ch21_1179_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "人开口前会咽口水。咽得越用力，后面的话越重。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "后半句你听到了吗？"
    voice "voice/ch21/ch21_1181_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "没有。断在静默里。"
    "静默比声音长。长的部分，落在谁的耳朵里——落在以后。方远把十四秒的底噪又听了一遍：背景里有空调外机的嗡声。"
    voice "voice/ch21/ch21_1182_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "三楼有空调，一楼没有。录音在三楼。"
    "他又把音量调小，听了第四遍。"
    voice "voice/ch21/ch21_1183_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "第一遍听内容，第二遍听背景。背景里有一扇门，从头到尾没关过。"
    "门没关。虚掩着的门，是留给谁进的？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "门没关——是给谁留的？"
    voice "voice/ch21/ch21_1185_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "或者，是给录音留的。"
    "技术宅的浪漫，冷得硌人。方远把录音倒回去，停在“你以为你干净”那半句。"
    voice "voice/ch21/ch21_1186_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这句不是问句。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "怎么听出来的？"
    voice "voice/ch21/ch21_1188_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "问句的尾巴会往上挑。这句是平的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "平的说明什么？"
    voice "voice/ch21/ch21_1190_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说明他早就知道答案。他不在问儿子，他在提醒儿子。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "提醒什么？"
    voice "voice/ch21/ch21_1192_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "提醒他，别以为没人知道。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "铁桶那声响，是第几秒？"
    voice "voice/ch21/ch21_1194_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "第十三秒。响之前，有一声很短的脚步。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "脚步，谁的？"
    voice "voice/ch21/ch21_1196_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "皮鞋。三步，从门里往外。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他在走？"
    voice "voice/ch21/ch21_1198_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他在退。"
    if flag_zhou_takes_pc:
            "方远盯着屏幕：“上周这台电脑在他手里抱了三天。文件夹还在，是运气。”"
    if flag_group_search:
            "文件夹从那天起缺了两个子目录。方远这周查到的，比上周少。"
    if flag_fang_hidden:
            "这两晚方远睡在我宿舍，录完音，他一直盯着门口。"
    if flag_fang_paused:
            "方远把手机翻过来扣在桌上：“我停过两周手。痒。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……“爸”。"
    voice "voice/ch21/ch21_1200_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我本来只想拍门禁。门是虚掩的。我没想听。"
    "他的爪在键盘上敲了两下，敲错了，删掉，又敲错。"
    voice "voice/ch21/ch21_1201_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "上次你在白板前保了他。我记着。所以我一个人去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你可以叫我。"
    voice "voice/ch21/ch21_1203_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你当时不在。你的手机关机了。"
    "我摸出手机。没电了——在讲台的袋子里躺了一晚。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……对不起。"
    "方远没接这句话。他打开许闻的访客单，放大。"
    voice "voice/ch21/ch21_1205_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "许闻进去的那天，门也是虚掩的。我查过监控，门开了一条缝，没人关。"
    "他停了两秒，盯着屏幕上的访客单，才接着说。"
    voice "voice/ch21/ch21_1206_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我不是怕。我是怕再来一个“虚掩着”。"
    "收录音前，方远把文件加密了一遍。密码设的是陈朗的生日倒过来。"
    voice "voice/ch21/ch21_1207_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么是倒的？"
    voice "voice/ch21/ch21_1208_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "正的太明显。你的生日全校都知道——连你妹都知道。"
    voice "voice/ch21/ch21_1209_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妹知道我生日！"
    voice "voice/ch21/ch21_1210_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "知道生日的人，不知道倒的。倒过来的东西只在我们脑子里——脑子里没有的，才是最深的柜子。"
    voice "voice/ch21/ch21_1211_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我想不起来怎么办！"
    voice "voice/ch21/ch21_1212_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "想不起来就来找我。我的脑子里有。"
    voice "voice/ch21/ch21_1213_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据不替人下结论。数据只把结论的台阶搭好，上不上，是人自己的事。"
    "收录音前，他又听了第三遍。这遍把耳朵贴在手机上，像贴着门。"
    voice "voice/ch21/ch21_1214_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据不会骗人。人会。你选。"
    "方远把显示器转了个角度，屏幕背面贴着一张标签，写着“许闻”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这显示器——"
    voice "voice/ch21/ch21_1216_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他的。失踪前一天，他把它放我桌上，说“你先用着”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他没说别的？"
    voice "voice/ch21/ch21_1218_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说了。他说“别乱翻我抽屉”。"
    voice "voice/ch21/ch21_1219_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我翻了。抽屉里只有一张纸，写着“灯下黑”三个字。"
    "方远收拾设备的时候手抖了一下，充电线掉在地上，他弯腰去捡，捡了两次才捡起来。"
    voice "voice/ch21/ch21_1220_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "手抖是低血糖。我今天没吃晚饭。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你吃了。"
    voice "voice/ch21/ch21_1222_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "吃了半碗。半碗不算。"
    voice "voice/ch21/ch21_1223_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "还有一件事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说，我记着。"
    voice "voice/ch21/ch21_1225_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "如果我出事，第三块地板。机房从门口数，第三块。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "地板下面？"
    voice "voice/ch21/ch21_1227_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "地板下面。别撬错了，第二块是空的。"
    "行政楼三层，灯还亮着。窗帘上那道影子站得笔直——站了至少四十分钟，从他们到楼下之前就站着。九点四十，灯灭了，灯灭之前，影子先动了。影子抬手看了看表。看表的动作，和我在保安亭对表的那个动作，弧度一样。"
    "我把这个弧度记进眼睛里，没记进本子。有些巧合，写下来就成了证据——证据会催人做蠢事。保安亭的灯也亮着，驼背保安站在亭外，看着这边的楼，他站的位置刚好能看见三楼那扇窗。"
    "下楼的时候，他们从保安亭前经过。保安抬手看了一次表，手腕转到某个角度停住，然后放下来，我记住了那个角度。我把怀表从兜里摸出来又放回去，表在兜里，硬得硌胸口。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "录音给我。"
    voice "voice/ch21/ch21_1229_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你选。选完别后悔。后悔是没用的变量。"
    $ vn3_focus("linmo")  # [vn3-wire]
    "做选择前的最后一眼：我先看行政楼的灯，灭了；又看方远的羽毛，立着；摸了摸怀表，秒针在走。三样东西都看了，然后我开口。开口之前的半秒，我咽了一次口水。方远看见了，没说。有的人开口前咽口水，是学别人的——学谁，方远没问。"
    "回宿舍的夜路，我走了一遍九月初走过的路线——东门，主路，宿舍。数出口，两个，还是两个。以前数完就回宿舍，今晚数完，我站在原地没动。我把怀表攥在手里走，表盖背面那个凸起硌了一下掌心，硌一下，就醒一下。"
    "回宿舍已经十一点半。宋辞坐在楼道口，帽衫的帽子没戴，耳朵露着。"
    voice "voice/ch21/ch21_1230_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "出事了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道？"
    voice "voice/ch21/ch21_1232_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你走路的声音变了。平时你上楼两只脚一起用力，今天一只脚拖着。"
    "我把录音放给他听，音量开到最小，两个人共用一只耳机。宋辞听完，摘了耳机。"
    voice "voice/ch21/ch21_1233_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这不是内鬼的台词。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那是什么？"
    voice "voice/ch21/ch21_1235_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "是儿子的。他在求他爸收手。求人的话，先说“收手吧”，不会先说“他们快查到了”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那先说“他们快查到了”是什么？"
    voice "voice/ch21/ch21_1237_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "是报账。他先报账，再求情——顺序对了，说明他练过。"
    "我把录音的事在右栏记了三条。第三条写完停住，在“爸”字外面画了个框。"
    menu:
        "相信方远，当面质问周叙":
            $ flag_believe_fang = 1
            jump ch21_a
        "相信周叙，认定录音是误会":
            $ flag_believe_zhou = 1
            jump ch21_b

label sc_14c977de_CH21_A_____:
    label ch21_a:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg activity_night")  # [vn3-wire]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    $ flag_believe_fang = 1
    "我没有喊。我先给方远发了一条消息：“在这儿等我。”然后我一个人去了活动室。灯拉开之前，我在门外站了十秒——听里面的动静。里面很安静，安静得能听见笔尖划过纸的声音。我推门进去，周叙坐在原位，围巾没摘，面前摊着一本台历，正在往上写什么。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "录音里那两个字，你解释一下。"
    "周叙的笔停了。他没抬头，先把台历合上，压在手下，然后才抬眼。"
    voice "voice/ch21_a/ch21_a_1239_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "哪两个字？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "“爸”。"
    "周叙沉默了。围巾上面那张脸没有变，只是右手压上了左腕。"
    voice "voice/ch21_a/ch21_a_1241_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "录音只有一半。后半句，你们现在不能听。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch21_a/ch21_a_1243_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "因为听了，你们会做蠢事。给我一周。一周后，我把所有东西摊给你们看。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "一周够你做什么？"
    voice "voice/ch21_a/ch21_a_1245_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "够我把能保的人，先保下来。"
    "方远推门进来——他没等在门外，他贴着墙根跟过来的。"
    voice "voice/ch21_a/ch21_a_1246_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "他喊了那两个字。数据不会骗人。"
    voice "voice/ch21_a/ch21_a_1247_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "数据也不会告诉你，他儿子这三年都干了什么。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以那是你爸。"
    voice "voice/ch21_a/ch21_a_1249_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯。"
    "周叙应了一声“嗯”，一个字，没有否认。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "从什么时候开始的？"
    voice "voice/ch21_a/ch21_a_1251_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "哪一件“从什么时候”？喊爸，还是攒证据？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "两件都算。"
    "周叙想了想，回答得很慢，像在挑能用的字眼。"
    voice "voice/ch21_a/ch21_a_1253_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "喊爸，从我记事起。攒证据——从我十三岁起。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "十三岁那年发生了什么？"
    voice "voice/ch21_a/ch21_a_1255_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "一件我到现在还在还的事。"
    "他站起来走到门口，手搭在门框上，又停住。"
    voice "voice/ch21_a/ch21_a_1256_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "方远。这两天别落单。"
    voice "voice/ch21_a/ch21_a_1257_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "少假惺惺。"
    voice "voice/ch21_a/ch21_a_1258_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……随你。"
    "门关上。屋里的灯闪了一下，接触不良。"
    voice "voice/ch21_a/ch21_a_1259_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这屋的电路，明天我查。"
    "他做什么都要查，第二天一早就动了手。我把录音收进怀表旁边那个兜——最贴身的一个。回去后我把录音文件改了名，文件名只有两个字：一周。白板上，我写了一遍“一周”，又擦掉了。白板上最后留下的是方远那个没擦的15:07。"
    voice "voice/ch21_a/ch21_a_1260_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你信他？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我信数据。一周。"
    jump ch22

label sc_26301aac_CH21_B___:
    label ch21_b:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg old_school_int_night", [bg_pan_h])  # [vn3-wire]
        $ vn3_bgm("urgent")  # [vn3-wire] bgm:urgent
    $ flag_believe_zhou = 1
    $ flag_fang_icu = 1
    $ item_recording = 1
    "我从楼道口出来，没有回宿舍。夜风从操场那边绕过来，我沿着旧校舍的墙根走，在后门停住。门虚掩着，周叙已经在里面等我。我推门进去，站定，先没说话，把手机从兜里掏出来，递过去；递到一半，手停了半秒，周叙看见了那半秒。"
    voice "voice/ch21_b/ch21_b_1262_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……你听见了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你喊他“爸”。"
    "周叙沉默了两秒，才接着往下说。"
    voice "voice/ch21_b/ch21_b_1264_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯。我从小看着他怎么管这所学校。录音给我，我处理。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "处理什么？删掉？"
    voice "voice/ch21_b/ch21_b_1266_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "收好。你听懂了多少，就信多少。剩下的，一周以后。"
    "我把手机递了过去。方远在旁边站着，羽毛塌下来，塌得很慢。"
    voice "voice/ch21_b/ch21_b_1267_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……你们随意。"
    "周叙把录音收好，围巾往上提了提，语气压得很平。"
    voice "voice/ch21_b/ch21_b_1268_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "回去睡觉。这事到此为止。"
    "他走的时候，在门口把台历落下了。蓝色的，摊开在十二月那页。他折回来拿，动作很稳——稳得像刚才什么都没发生。拿台历之前，他看了一眼方远。"
    voice "voice/ch21_b/ch21_b_1269_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "回去吧。别在这儿站着。"
    voice "voice/ch21_b/ch21_b_1270_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我站一会儿。"
    "周叙没再说什么，拉开门走了出去。"
    "第二天凌晨四点，陈朗的电话把我炸醒。"
    voice "voice/ch21_b/ch21_b_1271_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "方远从旧校舍二楼摔下来了！通风井的平台——报警说是意外！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你到的时候，看见什么了？"
    "陈朗在电话那头停了一下，声音发紧。"
    voice "voice/ch21_b/ch21_b_1273_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "平台边上有一只鞋。是方远的。"
    "他的声音在抖。电话那头有金属滚动声——他的手机掉了，屏幕还亮着，停在一个游戏界面上。他刚才在玩，接到电话的时候手一抖。医院走廊的灯白得刺眼，方远在里面，U盘还串在颈绳上，人昏迷着。护士推着车过来，换了一瓶液体。推车的轮子坏了一个，每转一圈咯噔一下。"
    "周叙来得比谁都早，站在病房门口没进去。他隔着玻璃看输液管滴了七滴，才转身；他在数，他什么都数。"
    voice "voice/ch21_b/ch21_b_1274_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……意外。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你自己信吗？"
    "周叙没有回答。他的右手压着左腕，压了很久。陈朗蹲在走廊尽头，鞋上全是泥。他抬头看见我，站起来，又坐回去。"
    voice "voice/ch21_b/ch21_b_1276_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，那只鞋我捡回来了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "交给警察了吗？"
    voice "voice/ch21_b/ch21_b_1278_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没交。我兜着。"
    "他从怀里把鞋拿出来，用校服包着。鞋摆在碎石上，鞋带系得整整齐齐，谁都没先弯腰。"
    "鞋他没敢交给学校，也没敢扔，塞回了宿舍床板底下——留着，是留个凭据。"
    voice "voice/ch21_b/ch21_b_1279_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "鞋带是系的。摔下去的人，鞋带不会系得这么整齐。"
    "我看着那根鞋带。系的是双结，结打在里侧——方远的系法。当晚十一点，陈朗又发来一条消息：老大今天晚自习没来。座位空着，书包还在。"
    jump ch22

label sc_19362d65_CH22______:
    label ch22:  # 📍 标记点
        $ vn3_unlock_chapter("ch22")  # [vn3-progress] 章节解锁 ch22
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg activity_night")  # [vn3-cg]
        $ vn3_bgm("reveal")  # [vn3-wire] bgm:reveal
    $ know_watch = 1
    $ know_note = 1
    if flag_fang_icu:
            "学校发了一张通知。白纸，黑字，只有两行：关于我校学生方远意外受伤的情况说明。下面没有盖章，只有班主任的签字。"
    else:
            "方远躺在宿舍养神，门口多了个不认识的“值日生”，借口像轮值，眼睛一直没离开楼道。"
    if flag_fang_icu:
            "事故后第三天，我决定整理活动室。"
    else:
            "宿舍养神的第三天，我决定整理活动室。他需要一件手上的活儿。手上有活儿，脑子就能歇一会儿。"
    if flag_fang_icu:
            "医院那边每小时报一次，报告的人只说三个字：还那样。"
    "活动室里没人。白板上15:07还在，没人擦。桌上那半杯水站了三天，水面落了一层灰。"
    "我把台历摞好，把椅子推齐，把粉笔收进盒里。收到一半，我发现自己按颜色在排。"
    "我停住了。按颜色排是周叙的毛病。跟谁待久了，会沾上谁的毛病。"
    "陈朗的铁皮铅笔盒在桌肚里，盒盖上有一道划痕。宋辞的长尾夹按大小码成一排。方远留下的那根网线绕成一个圈，圈得很圆。"
    "我把三样东西各归各位，然后去摘那幅画。我在白板前站了一会儿。白板上除了15:07，还有一道擦不干净的灰痕。"
    "我用手抹了一下，抹下来一层白。写过的字擦掉了，灰还在。"
    "台历上有一页被折了角，折的是12月31日那一格，那一格空着——空出来的格子，是留给人选的。"
    "画是抽象画，线拧成一团。开学那天周叙说，是上届学长留下的。"
    "画框脱手，背板磕在桌角裂开一道缝；背板后面是夹层，圆孔，螺纹。"
    "我愣了三秒。然后从兜里摸出怀表。"
    "表盖背面那个凸起对上孔，转了半圈；第一下没转进去——孔里有灰，我对着夹层吹了一口气，再对，再转，咔的一声，声音很小，在空屋子里却像有人开了门。"
    $ vn3_focus("linmo")  # [vn3-cg] cg13 期间不登台、不出名牌
    $ vn3_show_cg("cg13")  # [vn3-cg] cg13
    $ persistent.vn3_cg.add("cg13")  # [vn3-cg] cg13
    "表链垂下来，在锁孔旁边晃了两下，我按住表身没让它出声。"
    "门上方那张旧涂鸦被窗缝漏进来的光扫到，颜料起了皮。"
    "表盖的凸起刚插进去，门里传来很轻的一声响。门上方是上一届学生留下的涂鸦。"
    "夹层里是一本用日历纸装订的册子，和半张照片。"
    $ vn3_hide_cg("cg13")  # [vn3-cg] cg13
    "日历纸的背面有浆糊印——是从学校发的老日历上撕下来的，撕的时候连着背胶。撕的人不怕费事，怕的是这本东西被人一次看穿。"
    "照片上只剩一只眼睛——和旧校舍墙上那只，弧度一样。册子的字迹：左手，横画上挑。和纸条一样。和餐巾纸一样。和贺卡一样。"
    "我坐在地上，就着窗户的余光，从第一页读起。"
    "第一页：李成。警校。线人编号。往下的字越写越急：周叙＝贺明远的儿子，随母姓。但他递出来的全是假情报，孩子们安全。学生会里另有眼线。别信学生会。周叙可以争取。"
    "读到“周叙可以争取”的时候，我的手指在纸边上停了一下。哥哥的字，在急处反而更工整——像在跟自己较劲。"
    "第二页：转学手续。档案调到这所学校，是他办的。理由写的是“监护人工作调动”。"
    "第三页：一张手绘的巡逻图——保安亭到地下入口的每条路，都标了“走不了”三个字。图角一行小字："
    "我走不了的路线，就让弟弟也走不了。他把弟弟的档案调走，始末就是这么来的。"
    "第四页：保安排班表，手抄。换班时间用铅笔写，改过三次。最后一次改在旁边画了个圈，圈里写着“七分钟”。"
    "第五页：校长的车牌号，仓库的位置，地下入口的第二把锁。每一条后面都标了日期，日期后面标了“未证实”。"
    "第六页只有一句话，写得很大：别让他一个人走夜路。"
    "第七页画了学校的三个出口，每个出口旁边标了监控死角，死角用斜线画，画得很准。"
    "第八页只有两行：宋辞胃病，别让他跑。他跑不了长的。"
    "下面一行小字：陈朗家欠债，校长用钱。别让他一个人扛。"
    "第九页：方远的U盘，别收走。那孩子把命放在里面。"
    "最后一条：弟弟每天17:20路过保安亭。走得很快。睡不够。"
    "夹层的内壁上，有一股松木皂的味道。他定期回来，检查这个夹层。就在我每天17:20路过的时候。"
    "最后一页的日期是三天前。三天前他还在记。"
    $ vn3_stage_reset()  # [vn3-wire]
    $ vn3_scene("bg playground_day")  # [vn3-wire]
    "我捏着册子的手在抖。我把册子夹进外套内层，跑下楼梯，穿过操场，风灌进领口，我没减速。"
    "跑到一半，我绕开了主路的巡逻岗，沿着草坪边跑。怀表在兜里一下一下撞着胸口，撞得生疼。"
    "跑到体育场看台边。驼背保安正在交接班。看见我，站住了。"
    $ vn3_focus("linmo")  # [vn3-cg] cg14 期间不登台、不出名牌
    $ vn3_show_cg("cg14")  # [vn3-cg] cg14
    $ persistent.vn3_cg.add("cg14")  # [vn3-cg] cg14
    "我在看台边上停住，没再往前。跑道那头，两个制服保安面对面站着，帽檐都压得低。"
    "风从场面上扫过去，谁都没先开口。一个抬了抬下巴，另一个把手垂回身侧。"
    "交接班的另一个保安从亭里出来，看了我一眼。"
    "交接班的动作做得很熟：钥匙串从一只手交到另一只手，两个人各说一句“后门锁卡”。"
    $ vn3_hide_cg("cg14")  # [vn3-cg] cg14
    "老保安：后门的锁卡，别硬拧。"
    voice "voice/ch22/ch22_1280_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "知道。"
    "老保安说着，又抬眼把我看了一下。"
    "老保安：这孩子找你三回了。"
    voice "voice/ch22/ch22_1281_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "嗯。"
    "老保安：你们认识？"
    voice "voice/ch22/ch22_1282_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "老乡。"
    "老保安点了点头，走了。走了两步又回头。"
    "老保安：老林，你那口音，不像我们那儿的。"
    voice "voice/ch22/ch22_1283_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "待久了，改了。"
    "老保安：改得了口音，改不了走路。"
    voice "voice/ch22/ch22_1284_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "走路怎么了？"
    "老保安：你走路左脚轻。以前受过伤？"
    voice "voice/ch22/ch22_1285_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "摔的。"
    "老保安：摔的不会一直轻。"
    voice "voice/ch22/ch22_1286_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "那就还是摔的。"
    "老保安笑了一下，把钥匙串挂回腰上。"
    "老保安：你这人，问三句答一句。行，我也不问了。夜班我替你，你回去睡。"
    voice "voice/ch22/ch22_1287_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "不用替。"
    "老保安：替。你眼睛底下的青，比我孙女的黑眼圈还重。"
    "他走了，走到亭子拐角又回头补一句。"
    "老保安：老林，那孩子看你的眼神，不像老乡。"
    voice "voice/ch22/ch22_1288_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "……像什么？"
    "老保安：像看家里人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "帽子压着，摘了吧。"
    "帽檐底下的人没有动。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……看着我。"
    "对方的手抬起来，先摸了一下帽檐——像确认什么——最后也没摘，只抬了抬眼。"
    "他顺手抓了件保安外套，袖章没摘，穿得晃晃荡荡。"
    "压帽檐的时候，左手一直垂着，没有帮忙。"
    "松木皂的味道一下子浓了。那只眼睛——墙上画像里的那只——看着他。帽檐底下，那双眼睛和哥哥是一个颜色。"
    "我没先去看那双眼睛，目光先落在他手上——左手小指僵着，抬不直。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……哥。"
    voice "voice/ch22/ch22_1292_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "阿默。"
    "十一个月零九天。这两个字我等了十一个月零九天。"
    "我伸手碰了一下哥哥的袖口，袖口里侧磨得发亮，是警察学校作训服磨出来的那种磨法；林渊把帽子拿在手里，没再戴上。"
    voice "voice/ch22/ch22_1293_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "别在这站着。跟我走。"
    "交接班的保安在后面喊了一句：老林，晚上那趟你替我？"
    voice "voice/ch22/ch22_1294_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "回头：替。"
    "围墙缺口，铁丝网哗啦响。走出两百米，两个人都没说话。风把枯叶吹过鞋面。"
    voice "voice/ch22/ch22_1295_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我以为能把你隔在外面。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你把我转学到了案子里。"
    voice "voice/ch22/ch22_1297_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "……对。是我蠢。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你手怎么回事？"
    voice "voice/ch22/ch22_1299_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "搬东西压的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "压的不会压到小指。"
    voice "voice/ch22/ch22_1301_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "……抓人抓的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "抓谁？"
    voice "voice/ch22/ch22_1303_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "抓我自己。"
    "我没接。他把哥哥的左手拉过来，摊在自己掌心里看了两秒，又放回去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "日记里写“走不了的路线让弟弟走不了”。你走了，路线还是让弟弟走了。"
    "林渊沉默了半天，才开口说话。"
    voice "voice/ch22/ch22_1305_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "路线是我选的。选错了，不赖路。"
    "他左手小指僵着，抬不起来。我看着他，忽然想起那只只余眼睛的照片。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "照片是你。校长撕的。"
    voice "voice/ch22/ch22_1307_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他早查到我了。撕照片是警告。撕一张，我少说一句；撕到底，我就该走了。我留下，是因为你们的名单上有你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "校长知道你在这儿？"
    voice "voice/ch22/ch22_1309_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "知道。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他为什么不赶你走？"
    voice "voice/ch22/ch22_1311_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "留着我，比赶走我便宜。我在他眼皮底下，他看得见。赶走了，他不知道我在哪。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你每天站在那儿……"
    voice "voice/ch22/ch22_1313_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "站在那儿，他就不用找我。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你把自己当饵。"
    voice "voice/ch22/ch22_1315_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "饵也是岗。岗上看得见车，看得见人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "手怎么伤的？"
    voice "voice/ch22/ch22_1317_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "抓人。对方有刀。筋断了一根，接上了，不太听话。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "还能抓吗？"
    voice "voice/ch22/ch22_1319_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "能。抓不紧的东西，就用整只手。"
    "他说这话的时候，把左手握了一下，握得很慢。林渊从兜里摸出一张纸，纸折成八折。"
    voice "voice/ch22/ch22_1320_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你的课表。"
    "我展开。课表上每节课后面都有一个小记号：一个点，两个点，三个点。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这些点是什么？"
    voice "voice/ch22/ch22_1322_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你那节课有没有往窗外看。一个点是看了一次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你每天数这个？"
    voice "voice/ch22/ch22_1324_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "数了三个月。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数它干什么？"
    voice "voice/ch22/ch22_1326_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "看你还能看窗外。"
    voice "voice/ch22/ch22_1327_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "李成是警校的师兄。我进这行，是他带的。他把我交给韩队，自己去了别的地方。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "还联系得上吗？"
    voice "voice/ch22/ch22_1329_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "联系不上。联系不上，就当他还在。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "学校值班表上有你吗？"
    voice "voice/ch22/ch22_1331_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "有。打印的名字是“林卫东”，手写的名字是“老林”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "两个名字。"
    voice "voice/ch22/ch22_1333_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "一个给检查的看，一个给人叫。检查和叫人，不是一回事。"
    "我从兜里摸出那包肉干，塞过去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "陈朗给的。香辣。"
    voice "voice/ch22/ch22_1335_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我不吃辣。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他给的。"
    "林渊收了。收之前看了一眼包装，看了一眼日期。"
    voice "voice/ch22/ch22_1337_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "这孩子心实。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "实得有点傻。"
    voice "voice/ch22/ch22_1339_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "傻的人，才敢把东西给人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这十一个月你住哪儿？"
    voice "voice/ch22/ch22_1341_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "保安宿舍。上铺。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "吃什么？"
    voice "voice/ch22/ch22_1343_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "食堂。打完饭端回宿舍。保安可以打半份。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "半份够吗？"
    voice "voice/ch22/ch22_1345_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "够。夜班不饿。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "过年呢？"
    voice "voice/ch22/ch22_1347_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "保安不放假。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "妈打电话了。"
    "林渊听到这里，脚下停了一步。"
    voice "voice/ch22/ch22_1349_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "说我在地方面试。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "她信了？"
    voice "voice/ch22/ch22_1351_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "信了半年。第七个月她不问了。不问比问难对付。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "爸呢？"
    voice "voice/ch22/ch22_1353_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他那边更麻烦。工程队里有校长的人。我回去一趟，他就有理由来查我们家。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以你连年都没回。"
    voice "voice/ch22/ch22_1355_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "回了。初五回的。站楼下抽了一根烟，没上去。"
    "两个人在校门口的面馆坐下。老板认得他。"
    "老板：老林，还是素面？"
    voice "voice/ch22/ch22_1356_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "两碗。一碗加蛋。"
    "老板：加给谁？"
    voice "voice/ch22/ch22_1357_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "加给他。"
    "老板端面的时候多放了一碟咸菜。"
    "老板：老林每回都坐角落。今天带人来，稀客。"
    voice "voice/ch22/ch22_1358_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我弟。"
    "老板看了我一眼，点了点头，没多问。"
    "老板：弟弟就多吃点。这碗我请。"
    voice "voice/ch22/ch22_1359_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "不用。"
    "老板：不用就当我欠你的。你上回帮我赶走那两个醉汉。"
    "面上来。林渊先把蛋夹到我碗里，夹完用筷子把蛋按了按，让它沉进汤里。"
    voice "voice/ch22/ch22_1360_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "吃。别看我。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你瘦了。"
    voice "voice/ch22/ch22_1362_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "夜班都瘦。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你以前不吃素面。"
    voice "voice/ch22/ch22_1364_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "以前不用省。"
    "吃完他去柜台付钱，付的是硬币。硬币从兜里一把抓出来，数了两遍，数够才推过去。"
    "老板：下回不用数，我认得你。"
    voice "voice/ch22/ch22_1365_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "数清楚好。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这案子……你一个人查？"
    voice "voice/ch22/ch22_1367_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "上面只有一个人知道我在哪。韩队，警校同学。他的呼机号你背下来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么不存手机里？"
    voice "voice/ch22/ch22_1369_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "存了的东西会被翻出来。背下来的不会。"
    "号码是七位数。我背了三遍。背到第三遍，林渊抬手打断。"
    voice "voice/ch22/ch22_1370_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "行了。你是狼，不是复读机。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……哥。"
    voice "voice/ch22/ch22_1372_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "嗯。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你走之前，留了那本日记在活动室。你算到我会碰到画？"
    voice "voice/ch22/ch22_1374_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "画挂在哪儿，是我挂的。哪天掉，我算不出。但总有一天会掉。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你为什么自己不来取？"
    voice "voice/ch22/ch22_1376_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我每回来，都有人在看保安亭。我进活动室，等于告诉所有人我是谁。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你还进去过。"
    voice "voice/ch22/ch22_1378_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "进去过两次。一次挂画，一次换松木皂。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "换皂干什么？"
    voice "voice/ch22/ch22_1380_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "味道不对，你就找不到我。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你为什么把日记藏在画里？"
    voice "voice/ch22/ch22_1382_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "画是李砚画的。他失踪前把画交给我，说“挂在有人的地方”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "有人的地方？"
    voice "voice/ch22/ch22_1384_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "人多的地方，反而没人看画。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你恨他吗？"
    voice "voice/ch22/ch22_1386_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "恨是有空的人才有的东西。我没空。"
    "我把脸别到一边，怀里的日记被他抱得更紧。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这十一个月，你有没有想过不查了？"
    voice "voice/ch22/ch22_1388_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "想过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么时候？"
    voice "voice/ch22/ch22_1390_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你转学来的第一个礼拜。我在保安亭看你进门，你走得比谁都直。我就知道，你会自己走进来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你该拦我。"
    voice "voice/ch22/ch22_1392_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "拦了。我把你转到这所学校，就是拦。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这不叫拦。"
    voice "voice/ch22/ch22_1394_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我知道。但我想不出别的办法。"
    "林渊把我的手翻过来，看了看虎口。"
    voice "voice/ch22/ch22_1395_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "写字写的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你也有。"
    voice "voice/ch22/ch22_1397_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我的是枪磨的。"
    "两个人都没再说。面汤凉了，油在表面结了一层。我把饭卡从兜里摸出来，推到哥哥手边。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你拿去。食堂打半份，不够。"
    "林渊把卡推回来，推得很轻，和推纸条的动作一样。"
    voice "voice/ch22/ch22_1399_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "保安有保安的饭。你吃你的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我吃不完。"
    voice "voice/ch22/ch22_1401_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "吃不完就剩着。剩着也是你的。"
    "我把卡收回去。卡面上印着学校的校徽，鹰头，磨得快看不清了。"
    voice "voice/ch22/ch22_1402_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "怀表收好。钥匙只有这一把。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你那把呢？"
    voice "voice/ch22/ch22_1404_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "没有第二把。我开过一次，就够了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "开了什么？"
    voice "voice/ch22/ch22_1406_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "开了“要不要把你接进来”这个门。开完我把它锁上了。"
    "结账出门，天已经黑了。校门口的灯亮着，保安亭的灯也亮着。"
    "林渊把帽子重新戴上。戴之前，他看了我一眼。"
    voice "voice/ch22/ch22_1407_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "在学校里，别叫我哥。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch22/ch22_1409_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "有人在听。叫一次，我少一个晚上。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那我叫你什么？"
    voice "voice/ch22/ch22_1411_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "老林。跟他们一样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……老林。"
    voice "voice/ch22/ch22_1413_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "嗯。"
    "他转身往保安亭走，走了几步又停下。"
    voice "voice/ch22/ch22_1414_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "17:20。明天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "明天。"
    "路过保安亭，林渊把登记本推过来。"
    voice "voice/ch22/ch22_1416_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "写名字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "登记什么？"
    voice "voice/ch22/ch22_1418_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "访客。夜里进校要登记。"
    "我写了。写完看见前面几页有“林卫东”三个字，写了十几行，每行的时间都在17:20左右。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你每天记自己？"
    voice "voice/ch22/ch22_1420_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "记的不是我。是那个点。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "给谁看？"
    voice "voice/ch22/ch22_1422_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "给以后查的人看。纸上有名字，人才存在过。"
    "回宿舍已经八点。我把日记用一件旧T恤包好，塞在枕头底下。回宿舍的楼道口，宋辞正站在那儿等我。"
    voice "voice/ch22/ch22_1423_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你眼睛红的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "风大。"
    "宋辞看了我两秒，没再问，把一个信封递过来。"
    voice "voice/ch22/ch22_1425_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "明天帮我交。交给保安亭，姓林的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道姓林？"
    voice "voice/ch22/ch22_1427_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "值班表上写着。你今天的走路声，比平时轻。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "信封里是什么？"
    voice "voice/ch22/ch22_1429_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "挂号单的复印件。我给他一份。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "给他？"
    voice "voice/ch22/ch22_1431_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他那天问我胃怎么样。问的人，我都给一份。"
    "包的时候我数了一下页数，一共十一页；十一页，对应十一个月。"
    "我上弦，八圈半。躺下的时候，我想的是那半份饭。"
    "半份饭够一个夜班。夜班有多长，我没问。问了哥哥也不会说。"
    if flag_fang_icu:
            "那天夜里医院来了电话，说方远的手指动了一下。我在黑暗里坐起来，把日记抱到胸前，又放下。"
    "——林默的记事本：12月16日。怀表＝钥匙。暗格内壁有松木皂味——他定期回来查，一共两次，一次挂画，一次换皂。日记用日历纸订的，背面有浆糊印；转学手续是他办的，理由写“监护人工作调动”。“走不了的路线让弟弟也走不了”——转学是他的手笔。李成，警校，线人编号。保安排班表换班七分钟。校长车牌、仓库位置、第二把锁，全标“未证实”。最后一条：17:20，走得很快，睡不够。韩队呼机号七位，背下来了。相认时我先看的是手——左手，小指僵。老林。"
    menu:
        "问哥哥这十一个月怎么过的":
            $ know_yuan_reason = 1
        "先把整本日记读完":
            $ item_diary = 1
            $ know_yuan_undercover = 1
        "把日记拿给周叙看":
            $ flag_told_zhou_brother = 1
        "去看看方远":
            $ flag_fang_knows_brother = 1
            $ flag_vigil_fang = 1
            if flag_fang_icu:
                    "去医院念给他听，他守在床边，没有说话，只把凳子往床边挪了挪。"
            else:
                    "去宿舍看他，门口有人盯着，没多待。"
    menu:
        "陪周叙把证据清单核完页码":
            $ rel_zhou += 1
            "他核到一半停下：“这本日记，比我攒的三年都重。”"
            jump ch23
        "和陈朗一起给林渊送饭":
            $ rel_chen += 1
            "他冲保安亭喊“哥”，声音大得整条走廊都听见了。"
            jump ch23
        "陪宋辞把日记改成小说大纲":
            $ rel_song += 1
            "他把“别信学生会”五个字写成了章节名。"
            jump ch23
        "帮方远把键盘缝里的浮毛清干净":
            $ rel_fang += 1
            if flag_fang_icu:
                    "他昏迷着，我清出了一撮黑羽。"
            else:
                    "他盯着屏幕：“手别抖。”"
            jump ch23

label sc_2be5d2c5_CH23____:
    label ch23:  # 📍 标记点
        $ vn3_unlock_chapter("ch23")  # [vn3-progress] 章节解锁 ch23
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day")  # [vn3-wire]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    $ know_scarf = 1
    $ know_pen = 1
    $ know_nose = 1
    $ flag_chen_list = 1
    "上天台之前，我在楼梯口站了三秒。"
    "周一晚上，周叙给三个人各发了一条消息：“明天中午，天台。我把所有事说完。”"
    "陈朗收到消息的时候正在泡脚，脚盆踢翻了，水泼了一地。"
    "他回：“老大，你是不是要干傻事？”"
    voice "voice/ch23/ch23_1432_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "“不干。就是说清楚。”"
    voice "voice/ch23/ch23_1433_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "“那我一夜不睡，明天第一个到！”"
    "他真的没睡。第二天早上，他在操场跑了五圈，跑到校服后背湿透。"
    "他知道上去之后，有些东西就变不回去了。他还是上去了。"
    "天台的风从西边来，卷着操场的哨声。周叙背对着门口，围巾的一角抽在他脸上。听见门响，他没有回头。"
    voice "voice/ch23/ch23_1434_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "一周到了。"
    "他转过身，做的第一件事是深呼吸。吸一下，两下，三下。数出来的。"
    "晾衣绳上挂着两件校服，袖子被风吹直。栏杆上有一层锈，锈上落了灰。周叙把台历放在栏杆上，压了一块砖。"
    voice "voice/ch23/ch23_1435_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "风大。压着，别吹跑。"
    "台历翻在十二月。26日那一格，被铅笔画了一颗星。然后他伸手，把围巾一圈一圈拆下来。"
    $ vn3_show_cg("cg15")  # [vn3-cg] cg15
    $ persistent.vn3_cg.add("cg15")  # [vn3-cg] cg15
    "围巾拆开，夹层里掉出一枚 U 盘，线头还缠在针脚上。"
    "拆的动作很慢，像在拆绷带。每拆一圈，他把围巾在手里绕一道，不让它垂下去。"
    "拆到第三圈，他停了一下。停的时候眼睛闭了半秒。"
    "拆完，他把围巾叠成三折搭在栏杆上，压边，内翻，折法和餐巾纸的折法一样。我插在兜里的手指跟着动了一下。"
    "他的脖颈露在天光里，侧面有一片旧疤的边缘——浅的，烫过的痕。他没遮。"
    "我的视线在那片疤上停了两秒。周叙没有躲。"
    voice "voice/ch23/ch23_1436_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "十三岁烫的。我自己早不记得到底哪次了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪次？"
    voice "voice/ch23/ch23_1438_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "冬天。水壶。他说是我自己碰倒的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "是吗？"
    voice "voice/ch23/ch23_1440_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不是。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这围巾……"
    voice "voice/ch23/ch23_1442_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈织的。她织了两条，一条给我，一条留着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "留着的那条呢？"
    voice "voice/ch23/ch23_1444_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "在她柜子里。她说等我毕业再给我，让我有一条新的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "她不知道你天天戴这条？"
    voice "voice/ch23/ch23_1446_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "她知道。她说旧的贴身。"
    "围巾内侧缝着一截布套，倒出来的东西磕在栏杆上——一枚U盘，缠着绝缘胶布。"
    $ vn3_hide_cg("cg15")  # [vn3-cg] cg15
    voice "voice/ch23/ch23_1447_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这里面是我爸三年的证据。我一直在攒。"
    voice "voice/ch23/ch23_1448_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "攒了多久？"
    voice "voice/ch23/ch23_1449_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "三年。"
    voice "voice/ch23/ch23_1450_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "三年你就攒了一个U盘？"
    voice "voice/ch23/ch23_1451_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "U盘是新的。旧的换过四个。"
    voice "voice/ch23/ch23_1452_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "旧的呢？"
    voice "voice/ch23/ch23_1453_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "旧的埋了。"
    voice "voice/ch23/ch23_1454_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "埋哪儿？"
    voice "voice/ch23/ch23_1455_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "埋在我家后院。我妈种的那棵树下。"
    voice "voice/ch23/ch23_1456_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你爸不挖？"
    voice "voice/ch23/ch23_1457_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他不进后院。他嫌土。"
    "陈朗愣了一会儿，然后笑了一声，笑完又收住。"
    voice "voice/ch23/ch23_1458_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你比我狠多了。"
    voice "voice/ch23/ch23_1459_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我不狠。我只是算得久。"
    if flag_told_zhou_brother:
            "他把U盘递得更稳：“你哥早知道我在攒。他日记里写着“周叙可以争取”。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以“颈椎不好”。"
    voice "voice/ch23/ch23_1461_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "围巾洗过很多次，数据洗不掉。"
    "保洁阿姨拎着拖把上来，看见栏杆上摊着的围巾，停住。"
    "阿姨：这围巾谁的？"
    voice "voice/ch23/ch23_1462_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我的。"
    "阿姨：洗的时候别用热水。羊毛的，热水一烫就缩。"
    voice "voice/ch23/ch23_1463_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "您怎么知道是羊毛？"
    "阿姨：我织过。以前在纺织厂。"
    "她把拖把靠在墙边，走过来捏了捏围巾的边。"
    "阿姨：这线细。织的人手不重。"
    voice "voice/ch23/ch23_1464_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈织的。"
    "阿姨：你妈手稳。"
    "她说完拎起拖把，往下走，走到天台门口又回头。"
    "阿姨：小伙子，东西藏身上，别藏太久。藏久了，人就直不起腰。"
    voice "voice/ch23/ch23_1465_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……记住了。"
    voice "voice/ch23/ch23_1466_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这三年我不敢存电脑。拍完立刻传到U盘，U盘不离身。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "洗澡也带着？"
    voice "voice/ch23/ch23_1468_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "洗澡放在毛巾下面。毛巾一湿，我就知道有人动过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道？"
    voice "voice/ch23/ch23_1470_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我拧毛巾的方向。走的时候朝左，回来朝右，就是有人碰。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你爸知道你攒吗？"
    voice "voice/ch23/ch23_1472_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他知道我在记东西。他以为我记的是账。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你记的是什么？"
    voice "voice/ch23/ch23_1474_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "证据。账可以平，证据不能。"
    "他把那支转了很久的笔放在栏杆上，没有再转。"
    voice "voice/ch23/ch23_1475_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我撒谎的时候转得快。你可以记下来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "现在呢？"
    voice "voice/ch23/ch23_1477_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "现在不转。现在没有谎可撒。"
    "U盘接上电脑。文件夹一页页滚过。我数着——第七个是转账，第十三个是监控备份，第二十个是空文件夹，名字只有一个日期。"
    voice "voice/ch23/ch23_1478_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那天的账没做成。空文件夹是给我的提醒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么日期？"
    voice "voice/ch23/ch23_1480_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "11月8日。"
    "我记住了。11月8日是监控坏的那天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这些转账，都是给谁的？"
    voice "voice/ch23/ch23_1482_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "三个账户。一个是器材公司的，一个是印刷厂的，一个是食堂承包的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "金额呢？"
    voice "voice/ch23/ch23_1484_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "最大一笔八万。最小一笔三百。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "三百也要记？"
    voice "voice/ch23/ch23_1486_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "三百是给一个学生的。那学生后来转学了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么转学？"
    voice "voice/ch23/ch23_1488_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "因为他爸在厂里出事。我爸赔了三百。"
    "第三十七个文件夹：转账，名单，监控，还有一个文件夹的名字就叫“围巾”。"
    voice "voice/ch23/ch23_1489_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "起名那天没东西可命名了。就用它自己。"
    "“围巾”文件夹里有一个音频文件。时长，十四秒。"
    "音频里的底噪，和方远录到的那段底噪一模一样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这十四秒——"
    voice "voice/ch23/ch23_1491_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "完整版的前十四秒。你朋友录到的，是我故意没关的那扇门里漏出来的。"
    "周叙说到这里，顿了顿。"
    voice "voice/ch23/ch23_1492_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "门是我留的缝。他撞见，是他胆子大。录音能落在他手里，是运气。运气这次站在我们这边，下次不一定。"
    if flag_fang_icu:
            "林默：方远摔下去那天——"
    if flag_fang_icu:
            "周叙：不是我推的。"
    if flag_fang_icu:
            "林默：那是谁？"
    if flag_fang_icu:
            "周叙：我不知道。我到的时候，平台边的鞋已经在那儿了。"
    if flag_fang_icu:
            "林默：你为什么去平台？"
    if flag_fang_icu:
            "周叙：因为他给我发了一条消息。"
    if flag_fang_icu:
            "林默：什么消息？"
    if flag_fang_icu:
            "周叙：“我在平台上，你敢不敢来。”"
    if flag_fang_icu:
            "林默：他为什么叫你？"
    if flag_fang_icu:
            "周叙：因为我在他眼里，一直是那个“内鬼”。"
    "文件夹里还有一张扫描的照片。周叙翻过去的时候手快了一拍——没让我看清。照片角上有两个小字，前面那个被拇指压住，只露出一个“岚”字。"
    voice "voice/ch23/ch23_1503_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "文件首页。别看这个。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "岚？"
    "周叙的手停了。他没有否认，也没有回答。他把电脑合上，合得很轻。文件夹里还有一页，标题是“关注名单”。提交人一栏：C.L."
    "铁门哐当一声，陈朗冲上来，耳朵立着。"
    voice "voice/ch23/ch23_1505_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大！你真是内鬼？！"
    "周叙低下头，没有立刻抬头。"
    voice "voice/ch23/ch23_1506_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "对不起。"
    voice "voice/ch23/ch23_1507_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那李砚呢？许闻呢？"
    voice "voice/ch23/ch23_1508_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "许闻的事我没参与。我知道的时候，他已经不见了。"
    voice "voice/ch23/ch23_1509_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "李砚呢？"
    voice "voice/ch23/ch23_1510_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "李砚是我爸的事。我查到他画过通风图，我提醒过他别画。"
    voice "voice/ch23/ch23_1511_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他听了吗？"
    voice "voice/ch23/ch23_1512_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他画完了才告诉我。"
    voice "voice/ch23/ch23_1513_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你就没拦？"
    voice "voice/ch23/ch23_1514_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我拦了。我把他画藏起来。他自己又画了一张。"
    "陈朗愣了半天，尾巴垂着，忽然想起什么。"
    voice "voice/ch23/ch23_1515_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你为什么上次帮我挡校长的罚？"
    voice "voice/ch23/ch23_1516_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "因为你是真傻，不是装的。我爸想罚你退学，我说“他是我的人”，他才没动你。"
    "陈朗的眼圈一下子就红了。"
    voice "voice/ch23/ch23_1517_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我摸鼻子真是鼻炎啊——！"
    "他蹲下去，把脸埋进臂弯里，哭得像十四岁。哭的时候爪子扣着栏杆，扣得很紧——栏杆上的漆掉了一小片。"
    "周叙伸手想拍，又收了回去。他改成蹲下来，跟陈朗平视。"
    voice "voice/ch23/ch23_1518_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "哭吧。哭完把鼻子擦了，风大。"
    "陈朗哭够了，抬起头，鼻尖通红。"
    voice "voice/ch23/ch23_1519_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那以后我摸鼻子，你们谁都不许再记了。记事本也不许。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记了。"
    voice "voice/ch23/ch23_1521_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "划掉！"
    "我翻开记事本，把那几行“摸鼻子”一笔一笔划掉了。划完给他看。"
    "陈朗这才站起来，拍了拍裤子上的灰。"
    voice "voice/ch23/ch23_1522_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大。"
    voice "voice/ch23/ch23_1523_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯。"
    voice "voice/ch23/ch23_1524_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我们还算朋友吗？"
    voice "voice/ch23/ch23_1525_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你问这个，就已经算了。"
    voice "voice/ch23/ch23_1526_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我以后还叫你老大。"
    voice "voice/ch23/ch23_1527_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……随你。"
    voice "voice/ch23/ch23_1528_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "随我就是行。真的。"
    "关注名单的复印件打印出来摆在栏杆上。陈朗凑过来看，看完就不哭了。"
    voice "voice/ch23/ch23_1529_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这个是我交的。我以为，我以为只是作业。"
    voice "voice/ch23/ch23_1530_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "名单上除了我，还有谁？"
    voice "voice/ch23/ch23_1531_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "七个。"
    voice "voice/ch23/ch23_1532_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他们知道吗？"
    voice "voice/ch23/ch23_1533_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不知道。知道了就不叫关注名单了。"
    voice "voice/ch23/ch23_1534_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "名单上的人，都是我爸觉得“能用”的人。"
    voice "voice/ch23/ch23_1535_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "能用是什么意思？"
    voice "voice/ch23/ch23_1536_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "能用的意思，是有一个地方疼。"
    "陈朗把那页名单的复印件折起来，塞进袜筒。"
    voice "voice/ch23/ch23_1537_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这个我自己拿着。真的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "袜筒会掉。"
    voice "voice/ch23/ch23_1539_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "掉了我再塞。塞到它学会待着！"
    "天台上没人说话了。风把那页名单吹得哗啦响，周叙伸手压住。"
    "楼下的保洁阿姨仰起头，朝天台上喊了一句。"
    "阿姨：天台上的！别站栏杆上！掉下来我扫不干净！"
    voice "voice/ch23/ch23_1540_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没站！我蹲着！"
    "阿姨：蹲着也算！退后一步！"
    "陈朗往后退了一步，周叙也跟着退了一步。"
    "三个人各自收东西：周叙把U盘擦了一遍装回布套；陈朗把袜筒又提了提；林默把记事本翻开，在今天的页码上画了一道横线。"
    "横线下面，他写：今天没有秘密了。写完他自己划掉了。还有的。但比昨天少。陈朗走的时候，在楼梯口把袖子拉下来，盖住了手腕。"
    "陈朗先下了楼，天台上只剩下他们两个人。"
    voice "voice/ch23/ch23_1541_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你打算怎么收？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不是我收。是你爸收不了场。"
    voice "voice/ch23/ch23_1543_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这句话我记下了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你记在哪？"
    voice "voice/ch23/ch23_1545_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "记在台历上。26日那格。星是我画的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "画星是什么意思？"
    voice "voice/ch23/ch23_1547_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "重要的日子，先画上。画了就不会忘。"
    "周叙没再说母亲，也没说十三岁那年的事。"
    "现在只剩我们两个。他把围巾往下压了压，颈侧那道疤露出来，比围巾的颜色浅。他看了一眼，又盖回去。"
    "我没问疼不疼。问了，他也会说早不疼了。"
    if flag_chen_told_zhou:
            "周叙把U盘往前推了半寸：“作弊名单的事，他跟你说过。我知道。”"
    if flag_chen_told_fang:
            "陈朗的手机震了一下，方远发来的，四个字：“名单，我要。”"
    if flag_chen_secret:
            "只有我和陈朗知道看台那晚的话。他接过名单复印件时，手是稳的。"
    "——林默的记事本：12月19日。拆围巾像拆绷带，一圈一圈，拆到第三圈闭了半秒眼。围巾三折内翻——和餐巾纸一个折法，同一个人。围巾＝U盘，脖子上的疤是真的，“我自己早不记得到底哪次了。”第37个文件夹里的十四秒——门是我留的缝。第二十个空文件夹，名字是11月8日。照片只露半个“岚”字。关注名单，C.L.，塞进袜筒了。今天没有秘密了——划掉。还有的。但比昨天少。"
    if flag_believe_zhou:
            "改去方远宿舍找备份，机箱搁在哪儿，他记得比谁都清楚。"
    menu:
        "让周叙把话说完":
            $ know_zhou_mother = 1
            jump ch24
        "先问陈朗那晚的事":
            $ know_chen_shiver = 1
            jump ch24
        "收走U盘":
            $ item_usb_zhou = 1
            jump ch24
        "送U盘去方远机房":
            $ flag_fang_backup = 1
            $ know_usb = 1
            jump ch24

label sc_3db77668_CH24______:
    label ch24:  # 📍 标记点
        $ vn3_unlock_chapter("ch24")  # [vn3-progress] 章节解锁 ch24
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg lab_room_night")  # [vn3-cg]
        $ vn3_bgm("lonely")  # [vn3-wire] bgm:lonely
    $ know_abstract = 1
    $ know_menu = 1
    $ know_wrist = 1
    "林渊把一张手绘路线图铺在桌上。纸的，不是手机的。"
    voice "voice/ch24/ch24_1548_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "手机会被监听。纸不会。"
    "纸是气象记录纸，背面还印着气压曲线。我认得那种纸——哥哥抽屉里一沓，以前用来给他包书皮。"
    "路线图画得很细：保安亭、行政楼、旧校舍、地下入口，每条路旁边标了时间，时间的单位是分钟，不是“一会儿”。"
    "宋辞看了两眼，把图转成了速写，收进本子。"
    voice "voice/ch24/ch24_1549_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "纸会丢。所以要有两份。"
    "描第二份的时候他换了支铅笔——防断芯。两支笔，一份图。"
    "第一支笔画到一半，笔芯断了。他把断芯收进纸包，换第二支。"
    voice "voice/ch24/ch24_1550_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "断的留着。断过的地方，以后一看就知道。"
    "食堂的晚饭是这段日子里最安静的一顿。五个人坐一桌，没人说话。周叙把番茄牛腩里的番茄挑出来，放在一边，陈朗把它吃了。"
    voice "voice/ch24/ch24_1551_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你不吃番茄？"
    voice "voice/ch24/ch24_1552_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不吃。"
    voice "voice/ch24/ch24_1553_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "以前你都吃。"
    voice "voice/ch24/ch24_1554_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "以前是以前。"
    "陈朗没再问，把番茄吃完了，连汁都没剩。"
    "主任端着盘子路过，看见这一桌，停了一下。"
    "主任：今天怎么都不说话？"
    voice "voice/ch24/ch24_1555_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "在吃饭！真的，专心吃饭！"
    "主任：好。吃饭就吃饭。"
    "主任走了两步，又回过头来。"
    "主任：明天食堂做红烧肉。你们几个，来早点。"
    voice "voice/ch24/ch24_1556_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "主任，你请？"
    "主任：食堂请。我只管切。"
    "宋辞从医院回来，手背上贴着棉球。他把袖子拉下来盖住，谁碰跟谁急。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "医生怎么说？"
    voice "voice/ch24/ch24_1558_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "溃疡。面积不小。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "要手术吗？"
    voice "voice/ch24/ch24_1560_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "建议。我说等期末。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "等到期末会怎样？"
    voice "voice/ch24/ch24_1562_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "会疼。疼我熟。"
    "他从兜里摸出两个小纸包，把药片分成两份。"
    voice "voice/ch24/ch24_1563_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这份你拿着。行动那天。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你自己不吃？"
    voice "voice/ch24/ch24_1565_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我吃三片。剩下三片给你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "给我干什么？"
    voice "voice/ch24/ch24_1567_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "万一我倒了，你手里有能救命的药。也万一你倒了，没人管我。"
    "我把纸包收进贴身兜，和怀表放在一起。"
    voice "voice/ch24/ch24_1568_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "蓝的那个别一次吃两片。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch24/ch24_1570_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "吃两片会睡。睡过去就没人听见你喊了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你行动那天吃几片？"
    voice "voice/ch24/ch24_1572_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "一片。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "一片够吗？"
    voice "voice/ch24/ch24_1574_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "够我走完。"
    "陈朗在旁边听了半天，忽然插了一句嘴。"
    voice "voice/ch24/ch24_1575_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "要不我背你？"
    voice "voice/ch24/ch24_1576_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "背我你就跑不动了。"
    voice "voice/ch24/ch24_1577_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑不动就跑不动。"
    voice "voice/ch24/ch24_1578_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "跑不动的人都留在地下。"
    "陈朗没再说话，蹲下去把鞋带拆了，重新系了一遍，系得很紧。他说完把棉球按了按，按完把手放进兜里。"
    "器材室那边，陈朗去借撬棍。大爷还是那句话。"
    "大爷：撬棍不外借。"
    voice "voice/ch24/ch24_1579_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这次是救人！真的！"
    "大爷看了我两秒，把撬棍从桌底下抽出来。"
    "大爷：第三根了。前两根都没还。"
    voice "voice/ch24/ch24_1580_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这根一定还！我拿命押！"
    "大爷：命不值钱。押个日期。"
    "陈朗在登记本上写了日期，写完又添了一行：“不还就赔十块。”"
    "大爷朝本子上看了一眼，伸手把本子合上。"
    "大爷：十块不够。赔二十。"
    "大爷从抽屉里拿出两支手电，把手电推过来，推之前先在登记本上写了“手”字。"
    voice "voice/ch24/ch24_1581_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "又写“手”？"
    "大爷：记手。你们这几双手，我认得。"
    "大爷说着，抬眼看了林渊一下。"
    "大爷：你这双手最像。"
    voice "voice/ch24/ch24_1582_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "像什么？"
    "大爷：像当过兵的。也像当过贼的。"
    "林渊没接话，把手电塞进兜里。"
    "大爷又从抽屉里摸出两根绳子，扔过来。"
    "大爷：井里用。别用学校的，学校的绳子挂过横幅，晒脆了。"
    voice "voice/ch24/ch24_1583_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "大爷，你怎么什么都有？"
    "大爷：我在这屋里待了二十年。二十年，什么都得有一点。"
    voice "voice/ch24/ch24_1584_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你有没有……"
    "大爷：没有。别问。"
    voice "voice/ch24/ch24_1585_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我还没问呢。"
    "大爷：你脸上写着。"
    "绳子是麻的，新的时候搓过桐油，闻着有一股旧木头的味。林渊把绳子在手里过了一遍，过到一半停住，去找一头有没有断股。"
    "大爷：没断。我搓的。"
    voice "voice/ch24/ch24_1586_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你还会搓绳？"
    "大爷：我以前在船上干活。"
    voice "voice/ch24/ch24_1587_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你以前是渔夫？"
    "大爷：以前是以前。"
    "周叙最后到。他进来的时候手在门口扶了一下门框——那个动作和第一天的“拍门框”像，但这次是扶，不是拍。"
    "进门前，他在楼梯口被林渊拦了一下。"
    voice "voice/ch24/ch24_1588_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你是校长的儿子。"
    voice "voice/ch24/ch24_1589_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "是。"
    voice "voice/ch24/ch24_1590_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我该不该信你？"
    voice "voice/ch24/ch24_1591_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你弟信我一半。"
    voice "voice/ch24/ch24_1592_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "另一半呢？"
    voice "voice/ch24/ch24_1593_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "另一半我自己挣。"
    "林渊听完，往旁边让开了半步。"
    voice "voice/ch24/ch24_1594_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "进去吧。挣不来，我带你走。"
    voice "voice/ch24/ch24_1595_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "带我去哪？"
    voice "voice/ch24/ch24_1596_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "哪都行。只要不是这所学校。"
    "他把袖子往上卷。卷到一半停了停，又往上卷。身体先于语言承认了什么。"
    "左腕一道陈旧的疤，蜈蚣一样趴着，三道，深浅不一。"
    voice "voice/ch24/ch24_1597_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他第一次动手，是我十三岁。我挡在了我妈——周岚——的信托文件前面。以后每次都是。"
    "屋里没有人接话，安静了片刻。宋辞盯着那道疤看了很久，在本子上写了一行，又停住。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "信托文件是什么？"
    voice "voice/ch24/ch24_1599_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈的钱。她结婚前自己挣的，存在一个信托里，签字权在她。后来她签不动了，签字权到了我手里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你爸要那个签字？"
    voice "voice/ch24/ch24_1601_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他要那笔钱。他要的不是钱，是那笔钱能做的事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么事？"
    voice "voice/ch24/ch24_1603_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "买人。买器材。买一个学校的安静。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那签字你没签过？"
    voice "voice/ch24/ch24_1605_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "签过一次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪次？"
    voice "voice/ch24/ch24_1607_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "去年家长会。他把文件夹在成绩单下面，让我签。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你签了？"
    voice "voice/ch24/ch24_1609_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "签了。签完我三天没睡。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那三天你在干什么？"
    voice "voice/ch24/ch24_1611_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "把签的那张拍照。然后把原件换回去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "换回去了？"
    voice "voice/ch24/ch24_1613_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "换回去了。到现在他还以为我签的是那张。"
    "宋辞听完，在本子边角画了一道线。"
    voice "voice/ch24/ch24_1614_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "所以他从十三岁起，就在跟你爸换纸。"
    voice "voice/ch24/ch24_1615_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "换纸比吵架有用。"
    "陈朗在旁边听得半懂不懂，又插了一句。"
    voice "voice/ch24/ch24_1616_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "换纸是啥意思？"
    voice "voice/ch24/ch24_1617_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "就是他把他爸要的东西，换成了他爸不要的东西。"
    voice "voice/ch24/ch24_1618_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这我也会！我换过试卷！"
    voice "voice/ch24/ch24_1619_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你换试卷被抓了。"
    voice "voice/ch24/ch24_1620_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……那是第一次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你第一次拍是什么时候？"
    voice "voice/ch24/ch24_1622_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "校庆。手机藏在花盆里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "拍到了？"
    voice "voice/ch24/ch24_1624_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "拍到了。他站在后台，把一个信封交给器材公司的人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "画质呢？"
    voice "voice/ch24/ch24_1626_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "糊。糊也能认人。我认的是袖扣。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "袖扣？"
    voice "voice/ch24/ch24_1628_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "蓝的，两枚。他只有那一副。"
    "陈朗放在桌子底下的手悄悄攥了一下。"
    voice "voice/ch24/ch24_1629_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你妈知道你在攒证据吗？"
    voice "voice/ch24/ch24_1630_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "她知道。她只是不说。"
    voice "voice/ch24/ch24_1631_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "她不怕？"
    voice "voice/ch24/ch24_1632_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "她怕。她怕的方式是装作不知道。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你妈现在在哪？"
    voice "voice/ch24/ch24_1634_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "外地。疗养。她走的那天，我去车站送她。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "她说了什么？"
    voice "voice/ch24/ch24_1636_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "她说“别学我”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "别学你什么？"
    voice "voice/ch24/ch24_1638_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "别学我签字。"
    "宋辞在纸上写了一行，写完把那行圈了。"
    "菜单暗号的来龙去脉，周叙只讲到一半。"
    voice "voice/ch24/ch24_1639_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "菜单首字是报给他的暗号，只有他懂映射。“今天别来”“今天安全”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "两周前那张纸条呢？"
    voice "voice/ch24/ch24_1641_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不是暗号。那是我单独写给你的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "周五别去旧校舍。"
    voice "voice/ch24/ch24_1643_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯。你去了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你猜到了？"
    voice "voice/ch24/ch24_1645_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我猜到了。陈朗搬箱子是常态，你撞上只是时间问题。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你明知道，还让他去搬？"
    voice "voice/ch24/ch24_1647_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "搬箱子的是他，收尾的是我。你看到的箱子是空的——真正的东西周五早上就转移了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你把他的补考和搬箱子排在一个时段。"
    "周叙的手在半空停住了。"
    voice "voice/ch24/ch24_1649_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……你连这个都记了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我什么都记。跟你学的。"
    "屋里静了两秒，最后还是周叙先开的口。"
    voice "voice/ch24/ch24_1651_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那件事我没得选。他定的时段，我只改了日期——把周五改开一天，让你撞上的概率小一点。结果没小。"
    "他说完，第一次没有立刻接下一句。这个停顿，比所有的解释都值钱。"
    voice "voice/ch24/ch24_1652_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你把我们当什么？"
    voice "voice/ch24/ch24_1653_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "当人。"
    voice "voice/ch24/ch24_1654_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "人不是这么用的。"
    voice "voice/ch24/ch24_1655_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我知道。所以我把你们叫到这里。"
    "他把抽象画的照片投在幕布上。线条叠上通风图，重合。"
    voice "voice/ch24/ch24_1656_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这幅画是通风系统图。李砚画过同一张——他画完两周就失踪了。"
    "宋辞的铅笔尾在桌沿上轻轻敲了一下。"
    voice "voice/ch24/ch24_1657_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "所以他不是失踪。他是发现得太早。"
    voice "voice/ch24/ch24_1658_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "计划在这里。我继续当“内鬼”，把他引到地下实验室。你们从通风口进，第三个隔间的竖井。林默的哥哥带人在地面收。"
    "林渊把图转了个方向，指着通风井那一格。"
    voice "voice/ch24/ch24_1659_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "井口三道锁。前两道我开，第三道在实验室里。"
    voice "voice/ch24/ch24_1660_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "第三道我有钥匙。"
    voice "voice/ch24/ch24_1661_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你有？"
    voice "voice/ch24/ch24_1662_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我爸给我的。他说“以防万一”。"
    "林渊盯着我看了两秒。"
    voice "voice/ch24/ch24_1663_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他给你钥匙，是让你替他锁门。"
    voice "voice/ch24/ch24_1664_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我知道。所以我配了一把。"
    if know_entrance_locked:
            "周叙在图上的旧入口画了个叉：“焊死的那扇，别指望。走通风井。”他背菜名和暗号的时候，没有看纸。"
    voice "voice/ch24/ch24_1665_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "纸会丢。映射表在我脑子里，三年了。"
    "他背了一组“今天安全”的菜序。背到一半停住。"
    voice "voice/ch24/ch24_1666_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这条不能全背给你们。剩下的，你们自己想。知道得越少，被问出来的时候越安全。"
    "宋辞点头。方远的羽毛压了压——他不喜欢这个答案，但他懂这个逻辑。"
    voice "voice/ch24/ch24_1667_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "走廊那边，要有人把打手引开。"
    voice "voice/ch24/ch24_1668_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我引。"
    voice "voice/ch24/ch24_1669_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你引不动。他们认得你。"
    voice "voice/ch24/ch24_1670_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那谁引？"
    "宋辞没有接话，低头把药包按了按。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "再说。"
    voice "voice/ch24/ch24_1672_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我在想。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "想也别现在想。"
    voice "voice/ch24/ch24_1674_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "想事情不花钱。"
    if flag_fang_icu:
            "方远的位置空着。他的参与落在一张纸上：019，22:00，别提前，别延后。"
    else:
            "方远没来。他留在机房，把019设成定时，把三枚U盘插成一排。他说“人不来，数据来”。"
    "方远的技术方案写在纸上，字很小：22:00自动启动，断网也存本地，上传走两条线，一条对韩队，一条对打印机。"
    "最后一行：如果19号没上线，去第三块地板。"
    "林渊开口了。他说话像下指令，一个字都不多。"
    voice "voice/ch24/ch24_1675_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "打手两班倒。换班间隙，七分钟。"
    voice "voice/ch24/ch24_1676_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你怎么知道两班倒？"
    voice "voice/ch24/ch24_1677_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我数过他们的烟头。烟头的间距，就是换班的间距。"
    "周叙抬眼看了林渊两秒。"
    voice "voice/ch24/ch24_1678_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……爸说得对，你很难缠。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你爸会杀你。"
    voice "voice/ch24/ch24_1680_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他早想杀了。我挡了他三年财路。"
    voice "voice/ch24/ch24_1681_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我呢？我会不会坐牢？"
    voice "voice/ch24/ch24_1682_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你是证人，不是犯人。"
    voice "voice/ch24/ch24_1683_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "证人也要签字吗？"
    voice "voice/ch24/ch24_1684_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "签。签了就不能改口。"
    voice "voice/ch24/ch24_1685_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不改！打死都不改！"
    voice "voice/ch24/ch24_1686_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "别说打死。说活着。"
    "陈朗愣了一下，把这句话记进了训练日志。"
    voice "voice/ch24/ch24_1687_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我那天干什么？"
    voice "voice/ch24/ch24_1688_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "守走廊。有人上来，你跑。"
    voice "voice/ch24/ch24_1689_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑给谁看？"
    voice "voice/ch24/ch24_1690_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "跑给我看。你跑，我就知道上面有人。"
    voice "voice/ch24/ch24_1691_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我跑多快？"
    voice "voice/ch24/ch24_1692_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你能跑多快跑多快。别回头。"
    voice "voice/ch24/ch24_1693_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不回！我跟你讲，我这个人最不会回头！"
    voice "voice/ch24/ch24_1694_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "最好。"
    "林渊把路线图转了个方向，指着通风井那一格。"
    voice "voice/ch24/ch24_1695_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你们只管救人。对峙的屋子，我和警察进。你们进了别回头。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "韩队那边怎么配合？"
    voice "voice/ch24/ch24_1697_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他带人在地面。我给信号，他进门。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么信号？"
    voice "voice/ch24/ch24_1699_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "手电。闪三下。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "三下是什么意思？"
    voice "voice/ch24/ch24_1701_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "三下是“人到了”。四下是“人不在”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那要是你闪不出来？"
    voice "voice/ch24/ch24_1703_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "闪不出来，韩队就自己判断。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "十一个月前你也是这么把我挡在外面的。"
    "林渊没接话。屋里静得能听见幕布散热的声音。沉默半分钟之后，林渊才重新开口。"
    voice "voice/ch24/ch24_1705_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "……这次不一样。这次你在我背后，不是门外。"
    "这是他能说出口的最大让步。我没有再逼他。"
    "周叙笑了一下，尾巴尖跟着动了一下；这是我第一次看见那条尾巴动。"
    "我在走廊里见过另一面——纹丝不动的那面。现在，它动了。"
    "散会后各自准备。陈朗往护腕里塞照片；宋辞誊稿，誊完对着灯检查有没有洇。"
    if flag_fang_icu:
            "机箱已经在病房里，屏幕的光映着输液管。"
    else:
            "方远把019的进度条挂在屏幕上。"
    "陈朗把照片从钱包里抽出来，塞进护腕，贴着脉搏的那一侧。"
    voice "voice/ch24/ch24_1706_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "戴着，跑得快。"
    voice "voice/ch24/ch24_1707_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "照片不会让你跑快。"
    voice "voice/ch24/ch24_1708_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "会。照片热了，我就知道我还想活。"
    "周叙最后走。走到门口，他回头看了一眼那幅画。"
    voice "voice/ch24/ch24_1709_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "开学那天我说，画是上届学长留下的。这句是真的。我第一次撒谎，是补了后半句——“挂了七八年”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "挂了几年？"
    voice "voice/ch24/ch24_1711_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "一年。李砚失踪前一个月挂的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么补那句？"
    voice "voice/ch24/ch24_1713_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "因为你们问的时候，我还没想好怎么解释一幅画。"
    "他说完转身离开，门关得很轻。走到楼梯口，他停下来，把台历从兜里摸出来，翻开十二月。"
    "26日那格，星还在。他在星旁边添了两个字：活着。等我走到楼下，林渊已经在那儿等着了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "行动之后，你妈那份信托怎么办？"
    voice "voice/ch24/ch24_1715_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "签回去。签给我妈。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你爸会拦。"
    voice "voice/ch24/ch24_1717_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "拦不住。签字权在我手里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他不签呢？"
    voice "voice/ch24/ch24_1719_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他不用签。他只要进去。"
    "我没听懂这句话，周叙也没有多作解释。"
    voice "voice/ch24/ch24_1720_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "如果我没出来——"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你会出来。"
    voice "voice/ch24/ch24_1722_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "听我说完。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……你说。"
    voice "voice/ch24/ch24_1724_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "如果我没出来，日记交给韩队。别自己留着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch24/ch24_1726_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "留着的人，会被找上门。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你呢？"
    voice "voice/ch24/ch24_1728_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我不一样。我早就被找上门了。"
    "他说完拍了拍我的肩膀，拍了两下，手停在第二下上。"
    "回宿舍，我把书包清了一遍。该带的带，不该带的留下。"
    "怀表留下。记事本留下。铅笔带两支。我把手表摘下来，放在枕边，又戴回去，摘了两次才决定戴着。"
    if flag_fang_icu:
            "陈朗和我把方远的机箱搬进病房，方远在病床上报线序，机箱一路开着远程备份。"
    menu:
        "按这个计划执行":
            $ flag_plan_on = 1
        "让哥哥改路线":
            $ flag_yuan_lead = 1
        "行动前先送宋辞去医院":
            $ flag_song_hospital = 1
        "让方远做技术后手":
            $ flag_fang_hands = 1
            if flag_fang_icu:
                    "病房的机箱屏幕亮着，进度条一格一格走。护士进来换药，看了一眼，没敢碰。"
            else:
                    "机房的机箱屏幕亮着，进度条一格一格走，屋里没人打扰。"
    menu:
        "把自己那份备份名单留在他那儿":
            $ commit_zhou = 1
            "他背完最后一组菜名：“这次你不是外人。”"
            jump ch25
        "替他把作弊名单抄一份，自留底":
            $ commit_chen = 1
            "他把图贴在床头：“我跑得快，你放心。”"
            jump ch25
        "把稿子的三处藏点，抄进自己的记事本":
            $ commit_song = 1
            "他把我的字留在原稿上，没涂。"
            jump ch25
        "把 019 备份的钥匙和条子交给他，记下编号不落地":
            $ commit_fang = 1
            if flag_fang_icu:
                    "他没醒。我把热水放在他够得着的地方。"
            jump ch25

label sc_10821bfe_CH25____:
    label ch25:  # 📍 标记点
        $ vn3_unlock_chapter("ch25")  # [vn3-progress] 章节解锁 ch25
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg corridor_night")  # [vn3-wire]
        $ vn3_bgm("urgent")  # [vn3-wire] bgm:urgent
    $ know_wrist = 1
    "十二月二十五号夜里，五个人各过各的最后一夜。"
    "林渊巡最后一趟，走得很慢，每一道拐都停两秒。"
    voice "voice/ch25/ch25_1729_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "在台历上写“26日：交账”，写完把“交账”划掉，改成“了账”。"
    "宋辞把稿子从头到尾翻了一遍，翻到第五章，停住，把“另附”两个字描粗。"
    "陈朗在操场上试跑，跑到四百米终点，蹲下来，把鞋带重新系了一遍。"
    "方远在机房设019。设完，他把三枚U盘摆成一排，拍了张照。"
    "这张照片没有编号。他说“这张不发”。行动日的白天，是整个案子里最正常的白天。"
    "早自习，点名，全班到齐。第一节数学课讲数列，陈朗居然听进去了——他把等差数列换算成圈速，在本子上列了一排。"
    voice "voice/ch25/ch25_1730_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "公差是两秒！真的，两秒一圈！"
    "数学老师：陈朗，你站起来说说，公差为什么是两秒？"
    voice "voice/ch25/ch25_1731_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "因为我跑四百米，第一圈五十八，第二圈六十。"
    "全班笑了。老师也笑了，让他坐下。宋辞在最后一排誊稿，铅笔削得很尖。他誊一段，停一下，把纸角对齐。"
    "周叙照常广播晨会，声音从喇叭里出来，匀的。"
    "课间操的音乐照放。广播操做到第三节，我在队伍里数了一遍人头——五个，都在。第六节做到一半，他意识到自己在数，停了。"
    "数是方远的事。他的事是记住今天的太阳——很淡，像隔了一层纸。"
    if flag_fang_icu:
            "队伍里空一个位置。体育老师没点名，点名册上那一行被划了一道。"
    "班主任在课间把期末安排贴在门上，贴完拍了拍手。"
    voice "voice/ch25/ch25_1732_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "二十六号之后，谁也别请假。复习。"
    voice "voice/ch25/ch25_1733_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老师，二十六号晚上呢？"
    voice "voice/ch25/ch25_1734_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "晚上自习。"
    voice "voice/ch25/ch25_1735_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "自习到几点？"
    voice "voice/ch25/ch25_1736_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "十点。"
    voice "voice/ch25/ch25_1737_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "十点以后呢？"
    voice "voice/ch25/ch25_1738_zheng.ogg"  # [vn3-wire]
    $ vn3_focus("zheng")  # [vn3-wire]
    zheng "回家睡觉。"
    voice "voice/ch25/ch25_1739_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "好嘞！"
    "他坐下来，在训练日志上写了一行：“十点以后，睡觉。”"
    "中午的食堂人不多，周叙端着餐盘，点了一份番茄牛腩。"
    "今天的菜单，不在暗号上。这是给所有人看的：今天，什么都没发生。打菜的阿姨顺手给他多舀了一勺汤。"
    "阿姨：今天怎么吃这个？"
    voice "voice/ch25/ch25_1740_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "想吃。"
    "阿姨：想吃就多吃。汤管够。"
    "陈朗端着盘子过来，坐下，把番茄全挑到自己碗里。"
    voice "voice/ch25/ch25_1741_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你不吃番茄，我吃。真的，我最爱吃番茄。"
    voice "voice/ch25/ch25_1742_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你以前不吃。"
    voice "voice/ch25/ch25_1743_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "以前是以前。"
    "周叙没说话，把牛腩夹了两块给他。"
    "主任从桌边过，看见陈朗的盘子。"
    "主任：吃这么多，晚上跑得动？"
    voice "voice/ch25/ch25_1744_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑得动！真的，吃得多跑得快！"
    "主任：那就好。晚上别在楼道里跑，地滑。"
    voice "voice/ch25/ch25_1745_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不跑！我慢慢走！"
    "主任走了。陈朗低头把饭吃完，一粒没剩。"
    "宋辞中午也来了食堂，端着一碗粥。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你能吃？"
    voice "voice/ch25/ch25_1747_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "粥不算吃。"
    "他把粥喝了一半，把剩下的推到陈朗面前。"
    voice "voice/ch25/ch25_1748_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我不喝粥！"
    voice "voice/ch25/ch25_1749_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "喝。你今天要吃三顿。"
    voice "voice/ch25/ch25_1750_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么？"
    voice "voice/ch25/ch25_1751_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "跑的人，不能空着。"
    "陈朗把粥喝了，喝得很快，喝完把碗底给宋辞看。"
    "阿姨收档的时候，把剩下的两个鸡蛋塞给陈朗。"
    "阿姨：拿着。晚上饿。"
    voice "voice/ch25/ch25_1752_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "给钱！"
    "阿姨：记账上。"
    voice "voice/ch25/ch25_1753_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "记谁的账？"
    "阿姨：记你妈的。她上回来，说你瘦。"
    "下午的课，我一个字没听进去。他在笔记本上画了三个隔间，在第三个上面画了个圈，又涂掉。"
    "涂掉那个圈的时候，比当初画上去时用力得多。课间，宋辞把《灯下黑》放在他桌上。"
    voice "voice/ch25/ch25_1754_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "今天别带。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch25/ch25_1756_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "今天带它，就是告诉别人它重要。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那放哪？"
    voice "voice/ch25/ch25_1758_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "放我柜子里。柜子锁着，钥匙在药瓶棉花里。"
    "我听完没作声，把稿子又推回给宋辞。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你留着。你比我熟。"
    "宋辞看了我两秒，把稿子收进书包，收得很慢。"
    "下午最后一节，周叙在走廊尽头等我。"
    voice "voice/ch25/ch25_1760_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "如果我没回来，U盘在围巾里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你会回来。"
    voice "voice/ch25/ch25_1762_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我说如果。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那围巾呢？"
    voice "voice/ch25/ch25_1764_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "围巾留给陈朗。他冷。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他有很多衣服。"
    voice "voice/ch25/ch25_1766_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他缺一条能围的。"
    "周叙说着，把那把钥匙放进我的手心。"
    voice "voice/ch25/ch25_1767_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "第三道锁的钥匙。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你自己留着。"
    voice "voice/ch25/ch25_1769_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我进去，他们搜身。"
    "我把钥匙收进贴身兜，收在怀表旁边。"
    "傍晚时分，一行人陆续聚到活动室里。"
    "分工在活动室定下来之后，宋辞举起了手。"
    voice "voice/ch25/ch25_1770_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "诱饵我来。小说里这条路最顺——水房走廊，两个打手必经。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你胃正在出血。"
    voice "voice/ch25/ch25_1772_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我知道我自己的病。疼是真的，晕也是真的。他们扶人的时候，路就空了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他们不会扶。他们会拖。"
    voice "voice/ch25/ch25_1774_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "拖也空。拖一个人，两只手都占着。"
    "周叙看着宋辞，沉默地看了很久才点头。"
    voice "voice/ch25/ch25_1775_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……对不起，又要用你一次。"
    voice "voice/ch25/ch25_1776_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "用字难听。是我自己要去的。"
    "宋辞说完，顿了顿，又接着往下讲。"
    voice "voice/ch25/ch25_1777_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "再说，我写过这一章。这次，我按我写的来。"
    "林渊把时间表写在纸上，贴在桌角。"
    voice "voice/ch25/ch25_1778_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "十点整，周叙从正门引。十点零五，我和林默到通风口。十点二十，宋辞进走廊。"
    voice "voice/ch25/ch25_1779_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我呢？"
    voice "voice/ch25/ch25_1780_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "十点十五，楼梯口。有人上来，你喊。"
    voice "voice/ch25/ch25_1781_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我要跟阿默一起下井！"
    voice "voice/ch25/ch25_1782_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "你守楼梯。"
    voice "voice/ch25/ch25_1783_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我跑得快！真的，我全校第三！"
    voice "voice/ch25/ch25_1784_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "跑得快的人，守楼梯最合适。"
    voice "voice/ch25/ch25_1785_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么？"
    voice "voice/ch25/ch25_1786_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "追你的人追不上。"
    "陈朗琢磨了一下这个理由，还是坐下了。"
    voice "voice/ch25/ch25_1787_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "行。这个理由我服。"
    voice "voice/ch25/ch25_1788_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "喊什么？"
    voice "voice/ch25/ch25_1789_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "喊“着火了”。"
    voice "voice/ch25/ch25_1790_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "真着火了呢？"
    voice "voice/ch25/ch25_1791_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "真着火也喊“着火了”。"
    "安静了三分钟之后，还是周叙先开的口。"
    voice "voice/ch25/ch25_1792_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "着火了！三楼着火了！"
    "脚步声在楼梯口停了一下，随即又往楼下跑。"
    voice "voice/ch25/ch25_1793_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "又喊：真着火了！快跑！"
    "陈朗把这句记在训练日志上，记完又画了个圈。"
    "林渊把绳子截成两段，一段绑井口，一段缠腰。"
    voice "voice/ch25/ch25_1794_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "绳子不承人，承工具。人掉下去，绳子救不了。"
    voice "voice/ch25/ch25_1795_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那绑它干什么？"
    voice "voice/ch25/ch25_1796_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "绑东西。掉下去的东西，比人贵。"
    "他给每人发了一块布，布上画了个叉。"
    voice "voice/ch25/ch25_1797_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "蒙口鼻。井里有灰。"
    voice "voice/ch25/ch25_1798_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "井有三层。第一层到第二层，十七步。第二层到第三层，二十一步。"
    voice "voice/ch25/ch25_1799_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你怎么数的？"
    voice "voice/ch25/ch25_1800_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我下来过。"
    voice "voice/ch25/ch25_1801_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "什么时候？"
    voice "voice/ch25/ch25_1802_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "上个月。带着手电，没带人。"
    voice "voice/ch25/ch25_1803_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你一个人下来的？"
    voice "voice/ch25/ch25_1804_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "一个人下，两个人在上面拉绳。"
    voice "voice/ch25/ch25_1805_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "谁拉的？"
    voice "voice/ch25/ch25_1806_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "老保安。他以为我在修管道。"
    voice "voice/ch25/ch25_1807_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "第二层有一扇门。门后面是配电房。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "配电房有电吗？"
    voice "voice/ch25/ch25_1809_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "没电。闸被我拉了。"
    voice "voice/ch25/ch25_1810_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你一个人下来的？"
    voice "voice/ch25/ch25_1811_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "一个人下，两个人在上面拉绳。"
    voice "voice/ch25/ch25_1812_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "谁拉的？"
    voice "voice/ch25/ch25_1813_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "老保安。他以为我在修管道。"
    "定完分工，屋里安静了三分钟。没人说话，各干各的：陈朗擦鞋底；宋辞把稿纸夹进外套；我擦怀表。"
    if flag_fang_icu:
            "方远理的是病房那台机箱的线。"
    else:
            "方远理的是机房的线。"
    "安静三分钟之后，周叙先开了口。"
    voice "voice/ch25/ch25_1814_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "出发前，每人说一句想留的话。不写在纸上。"
    voice "voice/ch25/ch25_1815_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妹的手术费，差两万。谁有空帮她跑跑腿。"
    voice "voice/ch25/ch25_1816_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我本子的钥匙在药瓶棉花里。蓝布包着的稿子给林默。"
    if not flag_fang_icu:
            "方远：019原盘在22:00自动跑。别提前，别延后。另外——我的显示器，谁帮我还给许闻。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "……我哥欠我十一个月。今晚讨回来。"
    "周叙听完，点头。轮到他自己，他想了很久。"
    voice "voice/ch25/ch25_1819_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈的照片，在U盘第一张。别删。"
    "轮到林渊，他是最后一个开口说话的人。"
    voice "voice/ch25/ch25_1820_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我没什么留的。人都在。"
    "他说完把撬棍从桌底下抽出来，掂了掂。方远的位置空着。他的参与落在一张纸上——哥哥转来的字条，字迹是打印的："
    "“019在22:00自动跑。别提前，别延后。”"
    if flag_fang_icu:
            "字条改由病房窗台压着的那张补上——一样的字，他早写好了。"
    "出发前，陈朗把照片从钱包里抽出来，塞进护腕，贴着脉搏的那一侧。"
    voice "voice/ch25/ch25_1821_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "戴着，跑得快。"
    "真跑起来的时候，护腕里的照片先贴热了。出发之前，宋辞把保温杯递到了我手里。"
    voice "voice/ch25/ch25_1822_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "药你拿着。我不会喝的。现在不会，待会儿也不会。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你早打算好了？"
    voice "voice/ch25/ch25_1824_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这一章我写了四稿。前两稿我都在犹豫，后两稿没有。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "杯子里是什么？"
    voice "voice/ch25/ch25_1826_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "保温杯里泡的是加量的药。苦得像铁。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你不是不喝吗？"
    voice "voice/ch25/ch25_1828_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不喝。但味道得像。骗不过自己，能骗过别人。"
    "递完杯子，他把袖口的棉球又按了按。按的时候看了我一眼——一眼就够。"
    voice "voice/ch25/ch25_1829_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "如果我没出来，你别哭。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我不哭。"
    voice "voice/ch25/ch25_1831_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就好。哭的人写不好结尾。"
    if flag_song_hospital:
            "宋辞是下午从医院拔了针回来的。手背贴着棉球，袖子拉下来盖住，谁碰跟谁急。"
    if know_song_dream:
            "出门前他停了一下，说“我梦到的那块地，今天要用上了”。"
    "我把三支手电分下去，自己留一支。手电是器材室大爷的，外壳上贴着一块胶布，胶布上写着“3”。"
    "大爷的话我记着：第三根，别丢。"
    "出发前，我把韩队的呼机号在脑子里又背了一遍。背下来，别存——我照办了。"
    "出发前，我把口袋清了一遍：手电、钥匙、活页纸、怀表。那块怀表我犹豫了一下，最后还是带上了。"
    voice "voice/ch25/ch25_1832_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "表可以带。表不会响。"
    "十点差五分，五个人在活动室门口分开。周叙临走之前，把袖口往上卷了卷。"
    voice "voice/ch25/ch25_1833_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我爸九点五十到。我拖他十分钟。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "拿什么拖？"
    voice "voice/ch25/ch25_1835_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "拿我自己。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "拖不住就跑。"
    voice "voice/ch25/ch25_1837_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "跑不了。我一跑，他就知道里面有人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你怎么办？"
    voice "voice/ch25/ch25_1839_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我站着，跟他说十分钟的话。"
    "周叙走正门，林渊走后门，陈朗上楼梯，宋辞去水房。我最后一个出门。宋辞在走廊尽头等我。"
    voice "voice/ch25/ch25_1840_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我先走一步。你晚三十秒。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么三十秒？"
    voice "voice/ch25/ch25_1842_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "三十秒够你听清我的声音从哪儿来。听清了，你就知道路空不空。"
    "晚上十点整，行动在地下二层正式开始。周叙从正门引走校长前，回头看了一眼我。"
    "上楼之前，他在楼梯口停了两秒，把袖扣扣正。扣了三次，第三次才扣上。"
    "引走之前，他把围巾往紧里系了一圈。这次不是为了藏东西——是为了跑起来不掉。"
    "他用口型说了两个字，不是“对不起”，是“活着”。我、陈朗和林渊三个人摸到通风口位置。"
    "我在井口蹲下，摸了摸铁盖的边缘。边缘是热的——有人刚碰过。我蹲在井口，抬头看了林渊一眼。"
    "林渊听完，朝他重重地点了点头。"
    voice "voice/ch25/ch25_1843_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哥，下去以后，绳子谁拉？"
    voice "voice/ch25/ch25_1844_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "拴栏杆上。三个结。"
    voice "voice/ch25/ch25_1845_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没人看着？"
    voice "voice/ch25/ch25_1846_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "门锁了。看着的人进不来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哥。"
    voice "voice/ch25/ch25_1848_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "说。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你左手系得紧吗？"
    voice "voice/ch25/ch25_1850_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "系得紧。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "系不紧就说。"
    voice "voice/ch25/ch25_1852_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "系不紧会说。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你不会。"
    "林渊没接。他把绳子在自己腰上绕了两圈，绕得很紧，绕完扯了扯。"
    voice "voice/ch25/ch25_1854_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "绳子上我打了三个结。一个结断，还有两个。"
    voice "voice/ch25/ch25_1855_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "三个结是什么？"
    voice "voice/ch25/ch25_1856_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "保险。"
    voice "voice/ch25/ch25_1857_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "保险是啥？"
    voice "voice/ch25/ch25_1858_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "就是你可以放心往下爬。"
    voice "voice/ch25/ch25_1859_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哥，你手怎么了？"
    voice "voice/ch25/ch25_1860_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "划的。"
    voice "voice/ch25/ch25_1861_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "疼吗？"
    voice "voice/ch25/ch25_1862_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "不疼。"
    voice "voice/ch25/ch25_1863_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "骗人。"
    voice "voice/ch25/ch25_1864_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "疼也说不动。"
    if flag_told_zhou_friday:
            "水房外的走廊比计划里多了一个岗——校长那边，提前有了防备。"
    if flag_fang_icu:
            "路过住院部，我把一张字条压在方远窗台的信封底下——我们去了。回来给你讲。"
    else:
            "路过机房，灯亮着，方远把019号的进度条留在屏幕上没关。"
    "通风口的铁盖上，灰尘积得很匀——至少半年没人动过。林渊用撬棍挑开一条缝，先听的。听了十秒，才开。"
    "铁盖合上，下面黑了。陈朗的手电照在井壁上，光斑一晃一晃。"
    voice "voice/ch25/ch25_1865_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，我怕。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "怕就数。"
    voice "voice/ch25/ch25_1867_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "数什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数呼吸。"
    voice "voice/ch25/ch25_1869_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "数到多少？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数到不怕。"
    "陈朗数了。数到第十七下，手不抖了。"
    voice "voice/ch25/ch25_1871_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "下面有人走动。三个人。两个在走廊，一个在楼梯。"
    voice "voice/ch25/ch25_1872_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那怎么办？"
    voice "voice/ch25/ch25_1873_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "按计划。"
    "十点十五，陈朗站在楼梯口。他把“着火了”在心里念了三遍。念到第三遍，他发现自己声音在抖。"
    "他把手放在胸口，摸到护腕里的照片。照片是凉的。他等了半分钟，照片热了。"
    "对讲机贴在我耳边。十点二十，水房那边传来动静——先是脚步声，然后是宋辞的声音，压得很低。"
    voice "voice/ch25/ch25_1874_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两位老师，我胃疼，能不能扶我一下？"
    "一个粗嗓子：你是哪个班的？"
    voice "voice/ch25/ch25_1875_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "高二三班。我走不动了。"
    "粗嗓子：走不动就坐地上。"
    voice "voice/ch25/ch25_1876_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "坐地上更走不动。"
    "脚步声靠近了。然后是对讲机里的一声闷响，像有人撞到了墙。十点二十二分，对讲机里进来第二个声音。"
    "粗嗓子：这学生不对劲，脸白得跟纸一样。"
    "另一个：先拖进去，等校长来。"
    "另一个：校长在几楼？"
    "粗嗓子：三楼。先把这学生关起来。"
    "另一个：他口袋里是什么？"
    "粗嗓子：药。苦的。"
    voice "voice/ch25/ch25_1877_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……老师，我书包里有药。"
    "粗嗓子：药一会儿吃。"
    voice "voice/ch25/ch25_1878_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "现在吃。"
    "紧接着，楼上传来一声椅子倒地的响动。"
    voice "voice/ch25/ch25_1879_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "林默！看笔记本！"
    "随后是拖拽声、门响，接着一切归于安静。过了片刻，对讲机里又传来一句，声音很轻。"
    voice "voice/ch25/ch25_1880_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "林默。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在。"
    voice "voice/ch25/ch25_1882_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别回头。"
    "最后传上来的，是对讲机被踩碎的那一声响。"
    "我把对讲机从耳边拿下来，握在手里，握了三秒。"
    voice "voice/ch25/ch25_1883_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "宋辞呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在里面。"
    voice "voice/ch25/ch25_1885_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我们回去救他。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "回去，他白喊。"
    voice "voice/ch25/ch25_1887_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那怎么办？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "往前走。他要的是我们往前走。"
    "陈朗咬着牙，把手里那截绳子往腰上又绕了一圈。"
    "我从兜里抽出那本《灯下黑》。最后一页还是白的——封面夹层里掉出一张活页纸。"
    if item_novel_kept:
            "稿子从贴身兜里抽出，封皮还带着体温。活页纸是从作业本上撕的，铅笔字写得很挤——他写得急。"
    "“我会胃出血倒地，别管我，先救人。通风口在厕所第三个隔间。周叙不是坏人，他手腕上的疤是替他爸挨的打。”"
    "陈朗把活页纸举到灯下，手抖得字都在晃。"
    voice "voice/ch25/ch25_1889_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他早写好了。他早写好了！"
    if know_novel:
            "这张纸的折法和小说里夹的那张一样——左上折，压边。"
    if flag_song_saved:
            "活页纸翻过来，背面是空白的，只有一道压痕——写字用力留下的印。对着手电照，压痕是三个字：别回头。"
    else:
            "活页纸翻过来，背面还有一行小字——“别回头看我”，字比正面更轻。我把活页纸折了三折，塞进贴身兜。"
    "林渊从井口抬起头，看了我一下。"
    voice "voice/ch25/ch25_1890_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "走。"
    menu:
        "违抗宋辞，回去救他":
            $ flag_song_saved = 1
            jump ch25_a
        "相信宋辞，继续前进":
            $ flag_song_injured = 1
            jump ch25_b

label sc_21834b1f_CH25_A____:
    label ch25_a:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg glass_room_night")  # [vn3-wire]
        $ vn3_bgm("urgent")  # [vn3-wire] bgm:urgent
    $ flag_song_saved = 1
    "我当即调头往回走。调头之前，我把手里的活页纸折了三折——压边，内翻。手指记得住这个折法。"
    voice "voice/ch25_a/ch25_a_1891_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跟上：我跟你！真的！"
    "水房走廊，两个打手正把宋辞往储物间拖。宋辞的鞋跟在地上拖出两道印，拖得很直——他在控制自己别乱蹬，省力气。"
    "陈朗从侧面撞翻了头一个，撞的时候用肩膀，撞完自己先滚了半圈。"
    "我上前一把拽住宋辞的手腕。"
    "宋辞疼得说不出整句话，手指还死死勾着那支铅笔。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "闭嘴，喘气。"
    voice "voice/ch25_a/ch25_a_1893_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……对不起，耽误你们。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "再说话我就把你扔下。"
    "宋辞闭嘴了。耳朵却慢慢支了起来。"
    "陈朗把另一个人抵进隔间，反锁，抄起拖把杆别住了门。"
    "想了想，又把拖把杆横了一道——双保险。"
    voice "voice/ch25_a/ch25_a_1895_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "门的事，我懂。真的。"
    "粗嗓子在门里砸了两下，砸得门板直响。"
    voice "voice/ch25_a/ch25_a_1896_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "别砸了！再砸我加第三道！"
    "门里安静了一瞬，随即砸门板的声音更响了。"
    voice "voice/ch25_a/ch25_a_1897_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "加就加！"
    "说完他又拎来一只垃圾桶，顶在门把手上。背出楼用了十分钟。宋辞轻得像一捆稿纸——我背过米袋子，米袋子都比他沉。"
    "宋辞伏在他背上，气若游丝，还在交代。"
    voice "voice/ch25_a/ch25_a_1898_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "……隔间，第三个……"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记住了。"
    voice "voice/ch25_a/ch25_a_1900_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "铅笔……"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "拿着。"
    "宋辞这才闭眼。铅笔从他指间松开，我用另一只手接住了。"
    voice "voice/ch25_a/ch25_a_1902_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "（半梦半醒）：铅笔别弄丢……笔尾有铅芯编号……"
    "他的东西都有编号。和某只乌鸦一个毛病。"
    "多出来的十分钟里，井口那边传来一声闷响——林渊替他们挡了一手，右小臂被玻璃划开，血浸透了绷带。"
    if flag_yuan_lead:
            "他改过的路线绕开了玻璃房，伤口只蹭到前臂外侧，绷带缠了三圈就够。"
    voice "voice/ch25_a/ch25_a_1903_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "十分钟。记你们账上。"
    "宋辞伏在我背上，眼睛闭上，一路没再说话。"
    "校医室在楼下。我把宋辞放在门口的长椅上，敲了三下门。护士开门，看了一眼，没问，把人扶了进去。前后不到一分钟。"
    "宋辞被扶进去之前，抬手抓了一下我的袖子。"
    voice "voice/ch25_a/ch25_a_1904_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我在这儿等。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "等。"
    "门在身后关上，我转身就往井口跑。"
    "井口，林渊接应。三个人钻下去之前，林渊回头望了一眼水房的方向——望了两秒，把百叶窗的缝用手按严了。"
    jump ch26

label sc_28bc5994_CH25_B___:
    label ch25_b:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg shaft_night", [bg_pan_h])  # [vn3-wire]
        $ vn3_bgm("urgent")  # [vn3-wire] bgm:urgent
    $ flag_song_injured = 1
    "我把那张活页纸折好，揣进怀里。"
    voice "voice/ch25_b/ch25_b_1906_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默？阿默！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他说了，先救人。"
    "怀表和活页纸贴在一起，硌在胸口。我先爬。竖井里全是灰，铁锈味呛进喉咙。"
    "爬过第三个拐角，灰里的味道变了——草酸味。井壁的这一段被擦洗过。"
    "实验室的人有洁癖。或者，有人替他们打扫过路。"
    voice "voice/ch25_b/ch25_b_1908_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，宋辞会死吗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不会。"
    voice "voice/ch25_b/ch25_b_1910_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你怎么知道？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他还没写完结局。"
    voice "voice/ch25_b/ch25_b_1912_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那要是写完了呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "写完了他就出来贴“全书完”。"
    "陈朗没说话。抓铁梯的手，握得更紧了。"
    "井里的声音很清楚：自己的呼吸，陈朗的呼吸，还有一滴水，从很高的地方落下来，砸在铁上，隔四秒一滴。"
    "我数了七滴。第七滴落下的时候，身后宋辞的声音断了，像被门切掉的。"
    "陈朗在井壁下面仰着头，很久都没有动。"
    voice "voice/ch25_b/ch25_b_1914_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……他知道我们不会回头，所以才敢喊。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "爬。"
    "陈朗抬手擦了一把脸，重新抓上铁梯。陈朗回头看了一眼井口。井口是黑的，什么都看不见。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "别看。"
    voice "voice/ch25_b/ch25_b_1917_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我看一眼。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "看了就走不动。"
    "陈朗把眼睛闭上，往上又爬了一格。"
    voice "voice/ch25_b/ch25_b_1919_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "下次我走前面。先听到动静的先挨，我能挨。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没有下次。"
    voice "voice/ch25_b/ch25_b_1921_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "呸呸呸，有下次也不许这么用！"
    "井底的铁栅栏早就被人锯过，断口是新的。"
    "锯口的断面上挂着一小撮黑羽。乌鸦的绒羽。谁的黑羽都是黑的——可这一撮，是方远常缠在护腕里的那种。"
    "他在出事之前，就来锯过这排栅栏。有人给他们留了路。留路的人先走了一步。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "周叙。"
    "陈朗跟在后面喘着气，又补了一句。"
    voice "voice/ch25_b/ch25_b_1923_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "还有个锯栅栏的。回头给他也记一功！"
    jump ch26

label sc_1eccb893_CH26_____:
    label ch26:  # 📍 标记点
        $ vn3_unlock_chapter("ch26")  # [vn3-progress] 章节解锁 ch26
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg glass_room_night", [bg_pan_h])  # [vn3-wire]
        $ vn3_bgm("reveal")  # [vn3-wire] bgm:reveal
    "厕所第三个隔间，水箱后面是竖井口。下去的路比看上去长。竖井的壁上每隔一米有一道刻痕——正字，一横一竖，累计刻到了八十七。"
    "陈朗是倒数第二个下去的。他每下一格就在心里记一格，记到二十格的时候，上面的铁盖合上了。"
    voice "voice/ch26/ch26_1924_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默，盖上了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "知道。"
    voice "voice/ch26/ch26_1926_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "要是拉绳断了呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那就往上爬。"
    voice "voice/ch26/ch26_1928_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "往上爬多累。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "往下也累。"
    "林渊在最下面，脚先踩到底。他踩了两下，才说话。"
    voice "voice/ch26/ch26_1930_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "到底了。灰厚，别扬。"
    "有人在这条竖井里爬过很多次，用刻痕计深度。刻痕的最上面一行，字迹和“正”字一样规矩——方远式的规矩。"
    "陈朗伸手摸了摸岩壁最下面那道刻痕。"
    voice "voice/ch26/ch26_1931_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "八十七米？"
    voice "voice/ch26/ch26_1932_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "八十七趟。一趟一米。"
    voice "voice/ch26/ch26_1933_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "谁数的？"
    voice "voice/ch26/ch26_1934_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "数的人不在了。"
    "陈朗把手电往上照，照到刻痕最深的一段，那一段的横竖都刻穿了壁皮。"
    voice "voice/ch26/ch26_1935_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他数的时候，怕不怕？"
    voice "voice/ch26/ch26_1936_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "怕。怕也数。"
    "井底的浮灰很厚，上面一个脚印都没有。有人比他们早到，却没留脚印。林渊走的是另一条路。"
    "出去，是一条白得刺眼的走廊。灯管有一根在闪，闪的频率很稳——两秒一次。"
    "地面有拖痕，从上往下，一共两条。拖痕的尽头断在走廊中间，像被谁用拖把抹掉了。"
    "我蹲下去看断口。抹得很干净，干净到抹这一下的人知道自己会被人看。"
    "走廊两侧各有一道门，门上装着电子锁。锁是新的，指示灯是绿的。"
    voice "voice/ch26/ch26_1937_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "绿的是开着的。"
    voice "voice/ch26/ch26_1938_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "门都没关？"
    voice "voice/ch26/ch26_1939_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "有人给我们留门。"
    "我把“留门”写进右栏。写的时候手电照着门缝，缝里有一层薄灰，灰上没有指印。"
    "配电箱在走廊右墙，箱门开着。里面的闸刀全部朝下。"
    voice "voice/ch26/ch26_1940_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "闸是我拉的。拉的时候听见二楼有人骂。"
    voice "voice/ch26/ch26_1941_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "骂什么？"
    voice "voice/ch26/ch26_1942_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "骂电。"
    "摄像头在走廊尽头，镜头歪着，对着天花板。歪的角度很稳，不是被撞的，是被人调的——调到只能拍到天花板。"
    "我把摄像头的位置记在左栏：走廊尽头，歪15度，盲区覆盖三道门。"
    "玻璃隔间两间，里面有人影动了一下。药架空了一半，墙上挂着编号牌，没有针管，没有床。"
    "药架的标签是一排铅笔写的小字：剂量、时间、体重。写字的人用的是左手——字往右倒。牌子上只有数字：07，11。"
    "07的牌子下面有一行被划掉的小字，划痕里还能读出半个字——砚。"
    "11号的牌子下面，划痕太深，读不出。陈朗把耳朵贴上去听了半天，回头。"
    voice "voice/ch26/ch26_1943_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……有人。活着。"
    "玻璃上有指印。两个手印，很小——小孩子的手。手印的位置不低，像是有人在玻璃上撑了很久，撑到手酸才放下来。"
    "隔间的门是插销。插销从外面插着，插得很紧。"
    "林渊把插销拔开。门开了一条缝，里面的空气是闷的，有一股药味和汗味混在一起的味道。"
    "里面坐着一个女孩，抱着膝盖。她看见光，先抬手挡眼睛，然后才看人。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "别怕。我们是学生。"
    "女孩：……几号了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "二十六号。"
    "女孩：我进来的时候是八号。"
    "十八天。她数过，或者有人替她数过。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "有人打你吗？"
    "女孩：没有。他们抽血。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "抽了几次？"
    "女孩：四次。第四次我不肯，他们按住我。"
    "陈朗在她面前蹲下去，把外套脱下来给她披上。"
    voice "voice/ch26/ch26_1948_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "穿上。外面冷。"
    "女孩接了外套，接的时候手抖，抖得扣子扣不上。"
    voice "voice/ch26/ch26_1949_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我帮你扣。"
    "他扣了三颗，扣到第三颗的时候手也抖了。"
    voice "voice/ch26/ch26_1950_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我手抖，不是怕。是冻的。"
    "女孩：我也不是怕。"
    voice "voice/ch26/ch26_1951_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你是什么？"
    "女孩：我是在想我妈会不会来找我。"
    "陈朗扣完第四颗，站起来，转过身去擦脸。"
    "登记本挂在第二间隔间的门外，只有两页。第一页写着07到14，第二页从15开始，后面的页被撕了，撕口很整齐。"
    "07那一行被划掉了，划得很重。11那一行后面写着一个字：在。其余的都是空的。"
    voice "voice/ch26/ch26_1952_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "07划掉了。"
    voice "voice/ch26/ch26_1953_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "划掉就是没了。"
    voice "voice/ch26/ch26_1954_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "没了是什么意思？"
    voice "voice/ch26/ch26_1955_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "本子上不写的意思。"
    "陈朗把登记本翻过来，看背面。背面有压痕，压痕是另一页的字，透过来只有几个偏旁。"
    voice "voice/ch26/ch26_1956_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "背面有字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "别刮。拍照。"
    "陈朗举着手电斜着打光，一连拍了三张。"
    "走廊尽头，贺明远从阴影里走出来。他进门先看了眼门口，才看向人——他看门口的习惯，和他桌上转茶杯的习惯，是同一件事：他要知道所有会动的东西在哪儿。"
    "袖扣很亮——他把袖扣又转了半圈。他看了一眼玻璃隔间。看的时候没走过去，只站在原地点了点头，像在确认库存。"
    voice "voice/ch26/ch26_1958_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "十一号还在。"
    "隔间里一时没有人接他的话。他也没指望人回答，自己接了一句。"
    voice "voice/ch26/ch26_1959_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "八号进来的，到今天十八天。抽了四次。"
    "陈朗垂在身侧的手悄悄攥紧了一下。"
    voice "voice/ch26/ch26_1960_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我记这些，不是因为我狠。是因为账要有数。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "账有数，人没数。"
    voice "voice/ch26/ch26_1962_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "人也有数。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那李砚是几号？"
    "贺明远转袖扣的那只手，停在了半圈上。"
    voice "voice/ch26/ch26_1964_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你很会问。"
    voice "voice/ch26/ch26_1965_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我儿子呢？"
    "周叙从贺明远背后慢慢走了出来。"
    $ vn3_show_cg("cg16")  # [vn3-cg] cg16
    $ persistent.vn3_cg.add("cg16")  # [vn3-cg] cg16
    if item_usb_zhou or know_usb:
            "U盘在我兜里，他递了出去——周叙在正门引人的路上，把原件拷了一份给他。方远核过校验码。"
    else:
            "周叙手里举着U盘。"
    voice "voice/ch26/ch26_1966_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "爸。你输了。"
    voice "voice/ch26/ch26_1967_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你以为你是我儿子，我就不敢动你？"
    voice "voice/ch26/ch26_1968_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你动我啊。你动我，我妈的信托你就一分都拿不到——签字权在我手里，你要不要现在试试？"
    "贺明远的爪在桌面上敲了两下，停住。这次没敲第三下。"
    voice "voice/ch26/ch26_1969_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "……你们还小。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这四个字，你说了四个月。"
    "贺明远的目光第一次落到我脸上，落得很实。"
    voice "voice/ch26/ch26_1971_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "四个月。你记了四个月。孩子，记性太好的孩子，活得累。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我爸也这么说。他欠我的也是四个月——不对，十一个月。"
    "贺明远没接。他的视线扫过我的手——那只抱着怀表的手。"
    voice "voice/ch26/ch26_1973_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你哥呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你猜。"
    voice "voice/ch26/ch26_1975_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "他就在这栋楼里。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你猜对了。"
    voice "voice/ch26/ch26_1977_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "周叙在正门拖了他六分钟。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "六分钟够干什么？"
    voice "voice/ch26/ch26_1979_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "够我们把井盖掀开，够陈朗把绳子系好，够宋辞在水房喊第一声。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你算过？"
    voice "voice/ch26/ch26_1981_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "算过。算得不准，偏了两分钟。"
    voice "voice/ch26/ch26_1982_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我早该把他调走。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你调不走。他自己会回来。"
    "周叙抬起手，把那枚U盘举了起来。"
    "玻璃里叠出两个人影，他举着 U 盘站在灯下面。两侧编号牌只亮着 054 和 057，001 那格黑着。"
    voice "voice/ch26/ch26_1984_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "账本、名单、转账、监控。还有你给教育局的那三笔。"
    "贺明远的眼睛动了一下，动得很小。"
    $ vn3_hide_cg("cg16")  # [vn3-cg] cg16
    voice "voice/ch26/ch26_1985_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你知道的比你妈多。"
    voice "voice/ch26/ch26_1986_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈不想知道。我想。"
    voice "voice/ch26/ch26_1987_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "知道了会怎样？"
    voice "voice/ch26/ch26_1988_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "知道了就得还。"
    "贺明远笑了一下。笑的时候，翎羽抖了抖。"
    voice "voice/ch26/ch26_1989_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我给过你所有东西。"
    voice "voice/ch26/ch26_1990_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你给过。所以我攒了三年。"
    voice "voice/ch26/ch26_1991_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你妈那三年，住院费是谁付的？"
    voice "voice/ch26/ch26_1992_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你付的。"
    voice "voice/ch26/ch26_1993_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "所以你现在拿信托来压我？"
    voice "voice/ch26/ch26_1994_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我不是压你。我是在算账。你付了三年，我妈给你签了六年。谁赚了？"
    voice "voice/ch26/ch26_1995_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "……账不是这么算的。"
    voice "voice/ch26/ch26_1996_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那怎么算？"
    voice "voice/ch26/ch26_1997_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "账是人算的。"
    voice "voice/ch26/ch26_1998_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那就对了。人算的账，人能翻。"
    "走廊那头有人影往这边来——不是贺明远的人，是二楼听见动静的护工。"
    "陈朗站到女孩前面，两只手张了开来。"
    voice "voice/ch26/ch26_1999_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "别过来。"
    "护工：我是护工。"
    voice "voice/ch26/ch26_2000_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "护工也别过来。"
    "护工站在原地，慢慢把手举了起来。"
    voice "voice/ch26/ch26_2001_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你手上拿的什么？"
    "护工：钥匙。"
    voice "voice/ch26/ch26_2002_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "扔过来。"
    "钥匙落在走廊上，响了一声。陈朗没捡，眼睛一直看着那个人。"
    "头顶上传来警笛声，林渊抬手看了一眼表。"
    if flag_song_saved:
            "右小臂的绷带从袖口露出来，他抬手时把它又按回去了。韩队看了一眼，没问。"
    voice "voice/ch26/ch26_2003_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "韩队的车。比我算的早两分钟——有人提前报了警。"
    if flag_fang_backup:
            "同一时刻，机房的自动备份跑完了——019号，全量。"
    if flag_fang_hands and flag_fang_icu:
            "病房的机箱在22:00自动录下了走廊对峙的全程，声音进了证据目录。"
    if flag_fang_hands and not flag_fang_icu:
            "机房的机箱在22:00自动录下了走廊对峙的全程，声音进了证据目录。"
    if flag_fang_friday:
            "箱内设备的照片也并进了证据目录，编号排在监控后面。"
    "警笛近了。韩队的声音先到，人后到。门被人撞开，两束手电光先扫了进来。"
    "韩队：地下？——林渊，你在下面？"
    voice "voice/ch26/ch26_2004_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "在。"
    "韩队：报位置。"
    voice "voice/ch26/ch26_2005_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "地下二层，走廊中段，玻璃隔间两间，人在里面。"
    "韩队：几个人？"
    voice "voice/ch26/ch26_2006_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "三个学生，一个孩子，一个成年人。"
    "韩队：成年人是谁？"
    voice "voice/ch26/ch26_2007_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "贺明远。"
    "对讲机那头，足足静了两秒钟。"
    "韩队：知道了。"
    "韩队：二楼还有没有人？"
    voice "voice/ch26/ch26_2008_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "两个护工。一个在走廊，一个在药房。"
    "韩队：有人拿家伙吗？"
    voice "voice/ch26/ch26_2009_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "钥匙。一大串。"
    "韩队：那就不是家伙。"
    voice "voice/ch26/ch26_2010_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "抽血的人手里有针。"
    "韩队：……知道了。"
    "灯管还在闪，两秒一次。我数了，数到四十七次的时候，警笛停了。"
    "韩队：都不许动！——周叙，你没事吧。"
    "开口两声是公事，最后一声才是私事。那枚U盘被人推到了桌子正中间。"
    voice "voice/ch26/ch26_2011_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "全部都在里面。转账、名单、监控，还有那半句录音的完整版。"
    "贺明远盯着周叙，沉默地看了很久。"
    voice "voice/ch26/ch26_2012_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我给过你所有东西。"
    voice "voice/ch26/ch26_2013_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这句话你说过了。"
    voice "voice/ch26/ch26_2014_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "说过了也是真的。"
    "周叙把U盘的绝缘胶布撕掉一角——布套里的东西，第一次见了光。"
    "递U盘的那只手很稳，这一次掌心没有出汗。"
    "韩队接过U盘，转头看了林渊一眼。"
    "韩队：老林，你手上那层灰。"
    voice "voice/ch26/ch26_2015_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "井里的。"
    "韩队：回去洗了再说话。"
    voice "voice/ch26/ch26_2016_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "先带人。"
    "韩队没再说，把U盘装进证物袋，袋口封条签了名字。"
    "韩队腰间的对讲机又响了一声。他低头听了两句，手指在封条上顿住，没立刻应声。"
    "韩队：拘传手续所里还要走一遍——人先看住，不能带出去，审批明早下来再动。"
    "他说“看住”两个字的时候扫了一眼贺明远，语气像在念一条早就背熟的流程。"
    "签完字之后，他抬起头看向我。"
    "韩队：你是记事的那个？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "是。"
    "韩队：记到哪儿了？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记到今晚。"
    "韩队：今晚归我。你从明天记。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "明天从哪儿开始？"
    "韩队：从你没看见的那部分开始。我这边有一份东西，明天给你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么东西？"
    "韩队：备案编号。你自己看不出来的那一段。"
    if flag_song_injured:
            "陈朗从储物间把宋辞背出来——他昏迷着，手里攥着铅笔，指节掰不开。陈朗用温水泡了半天，才把手指一根一根掰开。"
    if flag_song_saved:
            "宋辞伏在警车后座输液——那支铅笔在我兜里，他没还。"
    "贺明远被人带走的时候，经过了周叙身边。"
    "他停了一下，没看儿子的脸，看的是儿子的手腕。"
    voice "voice/ch26/ch26_2021_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "围巾摘了？"
    voice "voice/ch26/ch26_2022_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "摘了。"
    voice "voice/ch26/ch26_2023_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "摘了就别戴回去。"
    voice "voice/ch26/ch26_2024_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这条是我妈织的。"
    voice "voice/ch26/ch26_2025_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "我知道。"
    "他往前走了一步，又停住，这次是站在我面前。"
    voice "voice/ch26/ch26_2026_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你哥那只手，还僵着？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "没僵。"
    voice "voice/ch26/ch26_2028_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "僵了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么知道？"
    voice "voice/ch26/ch26_2030_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "他端碗的时候，碗边翘起来。翘了三年。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你闻得出今天是什么日子吗？"
    voice "voice/ch26/ch26_2032_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "二十六号。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不对。今天是第十一个月零十九天。"
    voice "voice/ch26/ch26_2034_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "……你数得真细。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我爸教我的。"
    "他被带下楼。皮鞋踩在走廊上，一声一声，走得很稳。"
    "走廊里剩下的人各自站着。陈朗蹲在女孩旁边，问她要不要喝水。林渊靠着墙，一直在看门口。韩队在清点证物，一件一件报名字。"
    "一个U盘，两本账，三张卡，一部手机，一串钥匙，还有一支铅笔。"
    "韩队：铅笔也算？"
    voice "voice/ch26/ch26_2036_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "算。他写字用的。"
    "韩队把铅笔也装进袋子，袋口写了“文具”。"
    voice "voice/ch26/ch26_2037_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "文具还要证物袋？"
    voice "voice/ch26/ch26_2038_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他写的字能要人的命。"
    "女孩说她姓何，上初二。八号那天放学，有人在路口叫住她，说她妈托人带话。"
    voice "voice/ch26/ch26_2039_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你妈呢？"
    "女孩：我妈在广东。"
    voice "voice/ch26/ch26_2040_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你信了？"
    "女孩：我不信。我叫了一声。没人应。"
    voice "voice/ch26/ch26_2041_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "叫的什么？"
    "女孩：叫我妈的名字。"
    "陈朗没再追问，把水杯递到女孩手边。女孩喝水的时候手还在抖，杯沿碰着牙，响了两下。"
    "我帮她站起来。她的腿麻了，站到一半又坐回去。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "坐一会儿。血流回来了再走。"
    "女孩：我还以为我的腿不行了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "腿没问题。是坐久了。"
    "女孩：你怎么知道？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我坐过。"
    "陈朗在那个女孩面前蹲了下来。"
    voice "voice/ch26/ch26_2045_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我背你。"
    "女孩：我很沉。"
    voice "voice/ch26/ch26_2046_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我背过更沉的。"
    "女孩趴上去，两只手抓着他的肩膀，抓得很紧。"
    "陈朗站起来的时候晃了一下，晃完就稳了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "方远呢？"
    if flag_fang_icu:
            "林渊看向病房的方向：人还没醒，病房那台机箱连着远端备份，一夜没断。"
    else:
            "林渊：机房。他的活干完了，人还没走。"
    if flag_fang_icu:
            "林默：病房那边怎么样？"
    else:
            "林默：他去机房干什么？"
    if flag_fang_icu:
            "林渊：备份。病房那台机箱连着远端备份，一夜没断。"
    else:
            "林渊：备份。他说数据不管人，人得管数据。"
    voice "voice/ch26/ch26_2051_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他一个人？"
    voice "voice/ch26/ch26_2052_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "一个人。一个人干得快。"
    "周叙站在女孩旁边，围巾摘了，脖子上什么也没有。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "冷不冷？"
    voice "voice/ch26/ch26_2054_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "冷。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那为什么不戴？"
    voice "voice/ch26/ch26_2056_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "戴了就像什么都没发生。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "本来就什么都没发生。"
    voice "voice/ch26/ch26_2058_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "什么都没发生，你手为什么还在抖？"
    "我低头看自己的手。抖得不明显，抖在指节上。"
    "我把记事本摊在膝盖上，写了两行，停住。"
    "陈朗背着何走过走廊，走得很慢，一步一步踩在拖痕上。趴在他背上的何，贴着耳朵小声说了一句。"
    "何：那个玻璃房子，我进去的时候有两间。"
    voice "voice/ch26/ch26_2059_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "另一间呢？"
    "何：另一间锁着。我听见里面有声音。"
    "陈朗停下来，回头看了一眼那扇关着的门。"
    voice "voice/ch26/ch26_2060_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "别去。"
    voice "voice/ch26/ch26_2061_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "里面有声音。"
    voice "voice/ch26/ch26_2062_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "声音不代表人还在。"
    "陈朗站在那儿，站了五秒，把何往上托了托，走了。"
    "我在那扇门上贴了一张纸，写上“此间未查”四个字。"
    "我翻回前一页，看着“账平，心就平”那一条——账到现在还没平。"
    "——林默的记事本：12月26日。竖井壁上的“正”字刻到八十七——八十七趟。编号07下面半个“砚”字——李砚是07；11号的划痕读不出。女孩说“我进来的时候是八号”——十八天。袖扣转了半圈。他看门口、转茶杯、看我抱怀表的手——他记人先记会动的东西。警笛，早两分钟。韩队：先公后私。“你们还小”，第三遍。递U盘的手很稳——这次没有汗。账还没平。"
    if flag_fang_icu:
            "把方远的设备连夜送去韩队的技术科，由那边先恢复镜像。"
    menu:
        "让周叙先说":
            $ flag_zhou_front = 1
        "先救受害者":
            $ flag_victims_first = 1
            "林渊先把何背到走廊尽头，用外套裹住，才回来处理对峙的事。"
        "让哥哥叫警察":
            $ flag_police_called = 1
            "警笛比计划早两分钟到。韩队的车停在旧校舍后门，车灯没关，他进门先看了表——人是催着过来的。"
        "恢复证据":
            $ know_edu_bureau = 1
    menu:
        "把外套披给周叙":
            $ flag_lin_guarantee = 1
            "他没推，手指在围巾原来的位置按了按。"
            jump ch_dispatch
        "背陈朗上台阶":
            $ flag_chen_backed = 1
            $ flag_chen_secret = 1
            "他在你背上小声说：“四百米你比我快。”"
            jump ch_dispatch
        "把小说塞进宋辞枕头下":
            $ item_novel_kept = 1
            if flag_song_injured:
                    "他的手指在被角勾了一下，像要勾住什么。"
            jump ch_dispatch
        "给方远留一张字条":
            $ flag_fang_hands = 1
            "字条上写：机房等我们。019还亮着。"
            jump ch_dispatch

label sc_ae9d8ce_CH27_TRUE_____:
    label ch27_true:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg rooftop_dusk")  # [vn3-cg]
        $ vn3_bgm("ending_true")  # [vn3-wire] bgm:ending_true
    $ flag_believe_fang = 1
    $ flag_fang_backup = 1
    $ flag_song_injured = 1
    "移交那天是个晴天。冬天的太阳晒得监控室的百叶窗发白，光条一格一格压在桌面上。"
    "监控室里坐了三拨人：韩队的警员，教育局督查组，还有六个学生。"
    "座位是韩队排的——学生坐后排，“证人不坐第一排”。六个学生里，陈朗坐得最直，宋辞把本子立在桌上，方远抱着电脑，林渊站在门口，周叙坐在最边上——离幕布最近的位置。"
    "U盘在幕布上放了四十分钟。放到那笔季度的“教育专项”转账时，领头的督查摘了眼镜，擦了三次。转账备注只剩两个字段：季度、收款方。"
    "擦完眼镜，他又把那一页重新放了一遍。"
    "放到许闻的访客单那页，后排有个很轻的声音。是陈朗。他把“啊”字咽回去一半，剩下半个变成了咳嗽。宋辞的铅笔尾在他手背上敲了一下——别出声。"
    "放到最后，是那半句录音的完整版。十四秒之后还有十一秒。"
    "十一秒里，贺明远说：“名单收齐了就处理掉。一个不留。”"
    "监控室里没人说话。领头的督查把眼镜重新戴上，这一回，擦都没擦。"
    "贺明远被带走的时候整了整袖扣。经过周叙身边，停了半步。"
    voice "voice/ch27_true/ch27_true_2063_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "签字的时候，笔要拿稳。"
    voice "voice/ch27_true/ch27_true_2064_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "爸。这句话我十三岁就听懂了。"
    "贺明远的袖扣转了一下，转到底，停住。"
    "韩队把人押出去前，回头补了一句。"
    "韩队：笔交出来。你儿子攒的东西，比你这三年签的所有字都值钱。"
    "贺明远从头到尾没有回头。"
    "门关上，走廊里那串皮鞋声走远了。周叙的手放在膝盖上，摊开，掌心朝上，摊了很久才收回去。"
    "第二天傍晚，一行人上了天台。"
    "周叙签放弃继承的那支笔，是公证处留下的公用笔——笔杆上缠着胶布。他签完，把笔帽扣好，放回桌上，笔尖朝下。"
    "桌上只摆着一份文件和一支笔。四下静着，没人说话。我站在楼梯口，没敢再往前。"
    "忽然想起那天黄昏——也是这样一张折叠桌，桌后坐着的人，把手交叠在桌上。"
    $ vn3_focus("linmo")  # [vn3-cg] cg17 闪回期间不登台、不出名牌
    $ vn3_show_cg("cg17")  # [vn3-cg] cg17
    $ persistent.vn3_cg.add("cg17")  # [vn3-cg] cg17
    "桌边那人没动，风把风衣下摆吹起一角；执笔的人站在一旁，笔垂在手里。"
    "门口的光切进来，有人停在门边，没再往前。"
    $ vn3_hide_cg("cg17")  # [vn3-cg] cg17
    "风从栏杆外头灌进来，我把念头压回去，眼前还是这份文件。"
    "文件上写得明白：签了这个，他母亲留下的信托就归基金会。"
    voice "voice/ch27_true/ch27_true_2065_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "确定。"
    "签完字，他从兜里掏出那支转了三年的笔，转了最后一圈，收进信封，封了口。信封上写着两个字：封存。"
    "方远在机房盯着恢复出来的硬盘，把最后一段监控导完，靠在椅背上。"
    voice "voice/ch27_true/ch27_true_2066_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "019原盘。全量。许闻案、李砚案，都够立案了。"
    "他把编号012到019的存档全部拷了一份，交给我。交接有仪式——他把U盘在袖口上擦了一下，才递出去。"
    voice "voice/ch27_true/ch27_true_2067_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "编号归你了。你要弄丢，我重新编号，也从020开始数。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么不从001？"
    voice "voice/ch27_true/ch27_true_2069_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "001是他。002是我们。001永远不会被重编。"
    "韩队临走之前，在机房门口站了一会儿。"
    "韩队：备案编号那件事，是我经手的失职。"
    voice "voice/ch27_true/ch27_true_2070_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "查无此件。"
    "韩队：……对。查无此件。"
    "他走了。走之前，他对我多说了一句。"
    "韩队：许母那块板子，让她再挂一周。等公告贴出来，她自己摘。程序走完，得让她亲手摘——不然她那口气，咽不顺。"
    "出院的宋辞坐在轮椅上，把一本新书的样稿拍在周叙腿上。《灯下黑》，扉页印着一行字——“献给骂我预言不准的傻逼们。”"
    voice "voice/ch27_true/ch27_true_2071_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "出版社砍了三个字，“傻逼们”保住了。"
    "周叙笑出了声。这半年的第一次。笑完他低头看了一眼扉页，用指腹把“灯”字上的一点灰抹掉了。"
    voice "voice/ch27_true/ch27_true_2072_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别抹。那点灰是印刷厂的。"
    "转学手续办完那天，他在校门口给每人发了一条同款围巾。五条。"
    "发围巾是有顺序的——先陈朗，再宋辞，再方远，再林渊，最后我。"
    "陈朗拆开自己那条，里面滚出一枚崭新的U盘，空的，贴着标签：新证据，随时找我。"
    voice "voice/ch27_true/ch27_true_2073_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "老大，你以后不用转笔了吧？"
    voice "voice/ch27_true/ch27_true_2074_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "嗯，不转了。"
    "他伸手去抓书包带，手指习惯性一抖——笔没在，空转了一下。"
    "校门口的人笑作一团。陈朗笑得最响，笑到一半突然停住，回头看了一眼教学楼三楼——校长室那扇窗。"
    "给宋辞的那条，他多系了一圈才递。"
    voice "voice/ch27_true/ch27_true_2075_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "系两圈勒脖子。"
    voice "voice/ch27_true/ch27_true_2076_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "勒的这圈，装的是“对不起”。"
    voice "voice/ch27_true/ch27_true_2077_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那你欠我的不止一圈。"
    voice "voice/ch27_true/ch27_true_2078_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我知道。剩下的记账上。"
    "给方远的那条，他先在手里抖了一下羽毛才递——学乌鸦理羽的样子，学得不像。"
    "方远接了，没说话。回去的路上他把围巾洗了，晾在机房的暖气片上——数据旁边，晾一条围巾。"
    "给林渊的那条，他递的时候站直了。"
    voice "voice/ch27_true/ch27_true_2079_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "叔叔的账，我记着。你们兄弟十一个月，有一半是我爸欠的。"
    "林渊接过围巾，在手里掂了掂分量。"
    voice "voice/ch27_true/ch27_true_2080_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "围巾挺沉。"
    voice "voice/ch27_true/ch27_true_2081_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "里面什么都没有。"
    voice "voice/ch27_true/ch27_true_2082_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "沉的不是东西。"
    "他把围巾折成三折，揣进外套内袋，折法跟折案卷一样。最后一条围巾，留给我。"
    voice "voice/ch27_true/ch27_true_2083_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "阿默。……最后一次这么叫，别嫌。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哥哥叫了八年，你排第二个。"
    voice "voice/ch27_true/ch27_true_2085_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那我不亏。"
    "我接过围巾，没系，抱在怀里。怀表在兜里，我把手按上去，按了一下。"
    "周叙看见我这个动作，没有开口问。"
    "许闻的母亲接到电话时，正在校门口收那块写名字的板子。韩队说：找到了，在医院，能认人。她坐在马路牙子上，把板子抱回了怀里。"
    "没立刻站起来。坐了有一根烟的工夫。"
    "板子上的马克笔字被她的手摩挲得发亮。她起身的时候，把板子转了个面——背面还有一行小字，之前一直冲着墙：妈妈知道你等着。"
    "——林默的记事本：1月17日。围巾五条，U盘五枚，全空。发围巾有顺序——先陈朗，最后我。给宋辞的多系一圈，“装的是对不起”。001是许闻，002是我们——001永远不会被重编。转笔，最后一次，空的。许母的板子背面还有一行：妈妈知道你等着。她自己摘的板子——韩队让她亲手摘。"
    jump ch28_true

label sc_e8ceed1_CH27_BAD______:
    label ch27_bad:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg principal_office_day")  # [vn3-cg]
        $ vn3_bgm("ending_bad")  # [vn3-wire] bgm:ending_bad
    $ flag_believe_zhou = 1
    $ flag_suspect_chen = 1
    "督查组最后定在一月八号进校检查。"
    "一月七号夜里十点，陈朗被叫进校长办公室。他进去之前给我发了条消息：校长找我，应该就是说补考的事。没事。"
    "我盯着“没事”两个字看了很久。他想回一句“我在楼下等你”，手在屏幕上停了停，回了“好”。"
    "我还是信了，这已经是他第四次选择相信。"
    "办公室里，贺明远没开顶灯，只开了台灯。台灯的光把他的影子投在墙上，翎羽的轮廓像一圈火。"
    $ vn3_show_cg("cg19")  # [vn3-cg] cg19
    $ persistent.vn3_cg.add("cg19")  # [vn3-cg] cg19
    "他手里攥着妹妹的复查单，肩膀被人按住，脸上却不敢露出半点不服。"
    voice "voice/ch27_bad/ch27_bad_2086_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "将功赎罪。地下那层，明早八点前清干净。"
    voice "voice/ch27_bad/ch27_bad_2087_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我只是搬箱子的——"
    voice "voice/ch27_bad/ch27_bad_2088_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "箱子是谁搬的，全校都看见了。你不说，我替你说。"
    "贺明远说到这儿顿了顿，又补了一句话。"
    voice "voice/ch27_bad/ch27_bad_2089_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你妹妹下周复查。路费，学校出。"
    "他说“学校出”三个字的时候，爪尖在桌上敲了一下。就一下。"
    voice "voice/ch27_bad/ch27_bad_2090_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……清干净是什么意思？"
    voice "voice/ch27_bad/ch27_bad_2091_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "字面意思。"
    voice "voice/ch27_bad/ch27_bad_2092_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "字面意思是搬走，还是烧掉？"
    voice "voice/ch27_bad/ch27_bad_2093_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "你猜。"
    "陈朗没猜。他站起来，椅子腿在地板上刮了一声。"
    voice "voice/ch27_bad/ch27_bad_2094_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "想清楚了再走。你走出这个门，明天全校都会知道箱子是谁搬的。"
    "陈朗站在门口，手搭在把手上，搭了大概十秒。"
    $ vn3_hide_cg("cg19")  # [vn3-cg] cg19
    voice "voice/ch27_bad/ch27_bad_2095_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我妹下周几号复查？"
    voice "voice/ch27_bad/ch27_bad_2096_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "十号。"
    voice "voice/ch27_bad/ch27_bad_2097_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "十号我在。"
    voice "voice/ch27_bad/ch27_bad_2098_principal.ogg"  # [vn3-wire]
    $ vn3_focus("principal")  # [vn3-wire]
    principal "乖。"
    "陈朗出来的时候，走廊的灯灭了一半。他靠在窗边站了很久，把那条消息删了，又打了一遍，又删了。"
    "最后发出去的是：阿默，没事，真的。他不知道，这句“真的”，是他这辈子最后一条发给林默的消息。"
    "第二天凌晨，小圈子被周叙叫进活动室。周叙坐在最中间，把“关注名单”的复印件放在桌上。"
    voice "voice/ch27_bad/ch27_bad_2099_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "陈朗。箱子、钥匙、名单。你自己说。"
    "陈朗看了一圈。我想起天台上那句“我不想骗你们”，想起五分糖的奶茶。可他最后只说了一句。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "箱子是你搬的。"
    "陈朗的脸一下子白了下去，尾巴也垂了。"
    voice "voice/ch27_bad/ch27_bad_2101_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……你也这么想？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我看见你搬的。"
    voice "voice/ch27_bad/ch27_bad_2103_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你看见的是箱子，不是我为什么搬。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你为什么搬？"
    "陈朗张了张嘴，又把嘴闭上了。他看了一眼周叙，又看了一眼方远，最后看回我。"
    voice "voice/ch27_bad/ch27_bad_2105_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "算了。"
    "他认了全部：设备、钥匙、名单。校长当众夸他“迷途知返”，给了他“将功赎罪”的机会。"
    "周叙把复印件收起来，收得很慢，一页一页对齐。"
    voice "voice/ch27_bad/ch27_bad_2106_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "陈朗。我从来没想过是你。"
    voice "voice/ch27_bad/ch27_bad_2107_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我也没想过是我。"
    "一月八号凌晨五点，旧校舍地下。陈朗被两个大人按在控制台前，掌心扣着引爆器的按钮——就是那只贴着“配电”标签的扁盒。"
    "他不按，小满的手术费就没了着落；他按下去，四个月来所有人的命就都折在这层地下——他最终还是按了。"
    "按之前，他最后想的是小满的雾化面罩——蓝色的，上面有个小熊贴纸。面罩是他买的，八块五。"
    "他按下去的时候，手心里全是汗。汗把按钮打湿了，第二下才按实。"
    "闷响从地底传上来，活动室的窗框抖了三抖。"
    "周叙冲进烟里去拽我和陈朗，被两个打手按住，一记闷棍，抬走了。"
    "抬走之前，他被拖过我身边。他还有意识，眼睛睁着，对我比了个口型。"
    "他比的口型既不是“对不起”，也不是“救我”，是“别查了”。我伸手去抓他的袖子，抓到的是一片烟。"
    "再见到他，是在通报里：学生会原会长周叙，涉嫌组织、参与，已被刑拘。他认了主谋。一个字没辩。"
    "消息的另一边，是方远的病房——"
    if not flag_fang_backup:
            "三天后，医院下了第二次病危。再三天，走廊的灯白了一夜。U盘还串在他颈绳上，编号018，里面什么都没来得及存。"
    if flag_fang_backup:
            "他活了下来。右手落了毛病，握不稳鼠标。备份在机房019号。可那一夜之后，再没有人能把它放进任何一间法庭。"
    "陈朗退学那天，给我发了最后一条短信。“我摸鼻子真是鼻炎。”我把这条短信看了一夜。他回了三个字：我知道。"
    "消息发出去之后，对面始终没有回音。"
    "三天后，一个陌生号码打进来，童声，很轻。"
    "陈小满：哥哥什么时候回来呀？"
    "我没接。铃声响了十一声，停了。他始终没有回拨过去，他不敢。"
    "第二通打来是在周五晚上，响了两声就断了——像是被大人拿走了手机。"
    "活动室空了。黑线条的画还挂在墙上，管道一样，通向谁也不知道的地方。"
    "白板上还有方远没擦干净的15:07。有人用粉笔在上面添了一行小字：“方远住院，勿扰。”"
    "字是陈朗写的。字迹被雨水从窗缝洇过，糊了一半。"
    "我蹲在地上，把怀表放在地板中央。表还在走。"
    "表盖背面那个凸起，是我唯一没弄丢的钥匙。"
    "我伸手摸了摸墙面那道被烟熏黑的地方。手指拿下来，指腹是灰的。"
    jump ch28_bad

label sc_32a506ad_CH27_HIDDEN_____:
    label ch27_hidden:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg shaft_night")  # [vn3-cg]
        $ vn3_bgm("ending_hidden")  # [vn3-wire] bgm:ending_hidden
    "U盘放完最后一笔转账，方远把进度条停住。"
    voice "voice/ch27_hidden/ch27_hidden_2108_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "收款方落款，“教育专项”，季度，固定。沈仲文。"
    "教育局副局长。督查组里坐在主位的那个人。方远把落款那一页调了出来。"
    voice "voice/ch27_hidden/ch27_hidden_2109_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "校长自己删过账。对峙那晚恢复出来的数据里，被删的转账一共十七笔。删账的人，没想过账删不干净。"
    "韩队看了一眼那页，看了很久，最后说了一句。"
    "韩队：这页，我先不签。"
    voice "voice/ch27_hidden/ch27_hidden_2110_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "为什么？"
    "韩队：签了就得往上递。往上递，就得看是谁的手接。"
    "林渊把一份旧卷宗拍在桌上——林渊的线人档案，一年前的。"
    voice "voice/ch27_hidden/ch27_hidden_2111_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我当年查到这一步，就“失踪”了。沈仲文的手段比我爸文明，但快。"
    "他把卷宗翻到中间，指给我看一行小字。"
    voice "voice/ch27_hidden/ch27_hidden_2112_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "这是他当年给我的条件——“证据交我，人我保。”我交了三份证据。第四份还没交，人就“失踪”了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第四份是什么？"
    voice "voice/ch27_hidden/ch27_hidden_2114_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "是这张纸。纸上有他签字。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你留着？"
    voice "voice/ch27_hidden/ch27_hidden_2116_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "留着。留着就是还没交完。"
    "周叙从外地发来扫描件，一共两页。页脚一行小字："
    "“我爸也是被逼的。沈仲文手里有全校学生家长的把柄——房贷、病历、档案，什么都有。”"
    "扫描件的第三页是一张手绘的组织图，周叙画的。图的顶端只有一个代号：椅子。"
    "方远把图放大，放大到顶端的那个圈。"
    voice "voice/ch27_hidden/ch27_hidden_2117_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "椅子不是人。"
    voice "voice/ch27_hidden/ch27_hidden_2118_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "椅子怎么会不是人？"
    voice "voice/ch27_hidden/ch27_hidden_2119_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "椅子是位置。谁坐，谁说话都一样。"
    voice "voice/ch27_hidden/ch27_hidden_2120_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那椅子底下呢？"
    voice "voice/ch27_hidden/ch27_hidden_2121_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "底下是腿。四条腿，四个方向。"
    "督查组撤校前，沈仲文来了一趟。慰问，合影，握手。袖口露出一截蛇鳞的纹。合影拍出来的时候，他就站在正中间。"
    "贺明远站在正中间的习惯，和他一模一样。"
    "沈仲文：孩子们受委屈了。学校会善后，你们还小，往前看。"
    "他握过每个人的手。到我这里，多停了半秒。"
    "手很凉。握完，我的掌心留了一点消毒水的味道。"
    "医院来的人？还是医院里待惯的人？我没问。"
    "沈仲文：林默。令兄的事，局里会……跟进。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "跟进到哪一步？"
    "沈仲文：该到的那一步。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪一步是该到的？"
    "沈仲文笑了一下，笑意稳得挑不出破绽。"
    "沈仲文：你还小。长大了就懂了。"
    "他说完就上了车。车窗摇下来，又摇上去。"
    "车开走之后，我在原地站了一会儿。我把掌心那点味道记了下来——消毒水，混着一点铁锈。我闻过铁锈，在地下实验室的竖井里。"
    "宋辞站在队尾，把那句话原样写进了本子。"
    voice "voice/ch27_hidden/ch27_hidden_2124_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他跟贺明远，一个模子刻的。"
    voice "voice/ch27_hidden/ch27_hidden_2125_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "话都一样。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "所以话不是他们的，是那把椅子的。"
    voice "voice/ch27_hidden/ch27_hidden_2127_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那咱们搬椅子？"
    voice "voice/ch27_hidden/ch27_hidden_2128_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "搬不动。先记椅子腿。"
    "当天晚上，一行人聚到活动室。宋辞把一个新本子摆在活动室正中，翻开第一页。铅笔悬了一会儿，先画了一条横线，又擦掉。"
    voice "voice/ch27_hidden/ch27_hidden_2129_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "先空着。案子立了，再写。"
    "写完那道横线，他在新本子上落下五个字：第一案：教育局长。"
    voice "voice/ch27_hidden/ch27_hidden_2130_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这算立案吗？"
    voice "voice/ch27_hidden/ch27_hidden_2131_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "算。小说第一行。"
    voice "voice/ch27_hidden/ch27_hidden_2132_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "人手呢？"
    "我环视一圈。跑得快的，记性好的，会黑的，会写的，还有站在门口的一个保安。"
    "纸角一张张对齐，落款那支笔还没盖帽。桌下有人赤脚，004 的编号牌还没摆上来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "都在。"
    "成立不是喊口号。周叙从外地发来三条规矩，说是他睡不着的夜里想的："
    "一、不写名字，写编号——纸面上没有我们。"
    "二、不报时间，报月亮——圆与缺，我们说了算。三、不担保结果——我们查，让纸去赢。"
    "宋辞把三条规矩抄在新本子的第二页，抄完说："
    voice "voice/ch27_hidden/ch27_hidden_2134_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "第四条我来加——疼了要记账。别学我囤药。"
    voice "voice/ch27_hidden/ch27_hidden_2135_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "第五条我加——谁累了就喊，喊了别硬扛！真的，扛坏了大哥要哭的！"
    voice "voice/ch27_hidden/ch27_hidden_2136_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "第六条，数据不覆盖。"
    voice "voice/ch27_hidden/ch27_hidden_2137_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那是我哥的。"
    voice "voice/ch27_hidden/ch27_hidden_2138_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你哥的给他。"
    "林渊一直站在门口，背对着屋里，没有转身。"
    voice "voice/ch27_hidden/ch27_hidden_2139_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "第六条——都不许失踪。"
    "他说完就走了。脚步声在走廊里响得很稳。我把笔记本合上，推回桌子中间。"
    "陈朗趴在桌上，把第六条抄了一遍，抄完在“失踪”两个字旁边画了个圈。"
    voice "voice/ch27_hidden/ch27_hidden_2140_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这条我得记牢。"
    voice "voice/ch27_hidden/ch27_hidden_2141_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "为什么？"
    voice "voice/ch27_hidden/ch27_hidden_2142_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "因为我最容易不见。"
    jump ch28_hidden

label sc_bc051c3_CH27_ZHOU___:
    label ch27_zhou:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg rooftop_night")  # [vn3-cg]
        $ vn3_bgm("memory")  # [vn3-wire] bgm:memory
    $ flag_lin_guarantee = 1
    $ flag_zhou_takes_pc = 1
    $ flag_zhou_front = 1
    "这个案子查到最后，结得不清不楚。"
    if not flag_fang_backup:
            "证据差一口气，校长取保候审。"
    if flag_fang_backup:
            "校长判了。可判词里没有“教育专项”那六个字——那层卷宗，锁在教育局。判了他爸，只是把他爸挪进了一间更硬的屋子。"
    "韩队私下告诉林默：再有一次机会，就收网。周叙把林默约到了教学楼天台见面。"
    $ vn3_show_cg("cg20")  # [vn3-cg] cg20
    $ persistent.vn3_cg.add("cg20")  # [vn3-cg] cg20
    "天台上的风比上次小。周叙背对着门，面前的栏杆上摆着两本护照、一张卡，和一台老式计算器。"
    "他把围巾递过来。这条是备用的，谁冷谁拿着，还带着折痕。"
    "计算器是他母亲的。计算器背面贴着一张便签，字迹娟秀：阿叙，数要自己算。"
    voice "voice/ch27_zhou/ch27_zhou_2143_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我爸上面还有人。判词写不进卷宗的东西，会在校门口等着我们。我数过，他先动的会是你。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "报警。"
    voice "voice/ch27_zhou/ch27_zhou_2145_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "报过了。证据够判他，够不动他上面的人。所以——走。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "走，然后呢？"
    voice "voice/ch27_zhou/ch27_zhou_2147_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "然后查。我妈教我的——数要自己算。别人算给你的数，都是他想让你看见的数。"
    "他把两本护照放在栏杆上，还有那张卡。"
    voice "voice/ch27_zhou/ch27_zhou_2148_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我妈的钱，现在还挂着我的名字，他动不了。够我们查十年。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "这是逃。"
    voice "voice/ch27_zhou/ch27_zhou_2150_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这是查案的另一种写法。"
    "我站在原地，沉默了好一会儿。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你走之前，把那台计算器留下。"
    voice "voice/ch27_zhou/ch27_zhou_2152_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "为什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你用不着了。你要开始算别人没算给你的数——用脑子。"
    "周叙看着他，忽然笑了。这半年第二次。"
    voice "voice/ch27_zhou/ch27_zhou_2154_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "……你比我狠。好。"
    "那台旧计算器，就此在活动室留了下来。"
    voice "voice/ch27_zhou/ch27_zhou_2155_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那我带走什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "带走账。账在脑子里。"
    voice "voice/ch27_zhou/ch27_zhou_2157_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "账在脑子里会忘。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "忘了就重记。你会的。"
    "陈朗在天台口探出头，被周叙按着脑袋推了回去。"
    voice "voice/ch27_zhou/ch27_zhou_2159_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你欠我一顿炸鸡！"
    voice "voice/ch27_zhou/ch27_zhou_2160_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "记着。"
    voice "voice/ch27_zhou/ch27_zhou_2161_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "真的？你记着？"
    voice "voice/ch27_zhou/ch27_zhou_2162_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "真的。我记账，从来不赖。"
    voice "voice/ch27_zhou/ch27_zhou_2163_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你什么时候还？"
    voice "voice/ch27_zhou/ch27_zhou_2164_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "等我回来。"
    voice "voice/ch27_zhou/ch27_zhou_2165_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你要是不回来呢？"
    voice "voice/ch27_zhou/ch27_zhou_2166_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "那你找林默要。"
    "当天傍晚，陈朗宿舍的门把手上挂了一袋炸鸡，不凉不热，刚好入口。没署名。"
    "周叙自己欠下的债，从来不留名字。"
    "走之前，他最后一次去了学生会，把办公室钥匙按原位放好。"
    "钥匙放下去的时候，他在桌边站了一会儿，摸了摸桌角——那块被他转了三年笔的地方，漆掉了一小块。"
    "围巾拆下来之前，他先解开自己的布套看了一眼。布套里是空的，他早就把自己提前清空了。那条围巾最后留在了活动室的衣架上。"
    "宋辞在活动室，把围巾取下来，折好，放进抽屉。"
    voice "voice/ch27_zhou/ch27_zhou_2167_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我替他保管。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他要是不回来呢？"
    voice "voice/ch27_zhou/ch27_zhou_2169_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不回来也是他的。保管不是收。"
    "我把记事本复印了一份，塞进他的行李。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你查你的，我记我的。两个本子，别对不上。"
    "周叙翻了一下复印件，看到某一页停住了——那一页上记着他在食堂从不剩菜的那一行。"
    voice "voice/ch27_zhou/ch27_zhou_2171_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这页你也记？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "什么都记。"
    voice "voice/ch27_zhou/ch27_zhou_2173_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我剩过一次。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪次？"
    voice "voice/ch27_zhou/ch27_zhou_2175_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "初三那年。我妈住院，我在食堂吃不下，剩了半碗。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那我记错了。"
    voice "voice/ch27_zhou/ch27_zhou_2177_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "不用改。记错的也算账。"
    "他把复印件合上，收进内袋——贴胸口的那种。到机场他改了主意。护照塞回我兜里。"
    voice "voice/ch27_zhou/ch27_zhou_2178_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你的名字干净，别跟我绑在一起。查案的钱会按月到账，卡号你留着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你一个人？"
    voice "voice/ch27_zhou/ch27_zhou_2180_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "我认路。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "认路不代表不会走错。"
    voice "voice/ch27_zhou/ch27_zhou_2182_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "走错了就回来问路。"
    "安检口，他的背影混进人群。走了一段，他忽然停下，回头。"
    "隔着人流，他冲我比了一个手势——转笔的动作。空转，手里没有笔。"
    "我站在原地，看着他消失在闸机后面。我把怀表掏出来看了一眼，又放回去。"
    "——我的记事本（最后一页）：离开那天，没下雪。计算器留下了——“数要自己算”。记事本复印了一份给他，他看到“从不剩菜”那页停了停。安检口他比了个空转。炸鸡不凉不热，刚好入口——他连这个都算好了。他说“够我们查十年”。我数了，他数的是二十年。"
    $ vn3_hide_cg("cg20")  # [vn3-cg] cg20
    jump ch28_zhou

label sc_2fdbd5a4_CH27_CHEN_____:
    label ch27_chen:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg classroom_night")  # [vn3-cg]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    $ flag_chen_backed = 1
    $ flag_chen_secret = 1
    $ flag_victims_first = 1
    "案子结得不清不楚——证据缺的那一环，正好挂在陈朗身上。风口浪尖上，他把“内鬼”两个字抢到了自己头上。"
    "他找韩队“自首”，是揣着一兜东西去的：箱子上的胶带，钥匙的复刻照片，还有他手抄的名单——抄错两处。"
    "韩队：你知道这是伪证？"
    voice "voice/ch27_chen/ch27_chen_2183_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "知道。真知道。"
    "韩队：知道还拿来？"
    voice "voice/ch27_chen/ch27_chen_2184_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "因为我拿不出真的。"
    "韩队盯着两张截图看了很久，看完撕了，扔碎纸机之前说了一句。"
    "韩队：下次伪造，把打印份额的编号也编对。"
    voice "voice/ch27_chen/ch27_chen_2185_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……编号还有份额？"
    "韩队：每台打印机有份额。你这个号，是小学部的。"
    "陈朗听完，脸一下子红了。碎纸机响了十二秒。这件事到此为止。陈朗走到门口，又折了回来。"
    voice "voice/ch27_chen/ch27_chen_2186_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "韩队，我妹的复查单，能盖个你们医疗队的章不？盖了，学校报销。"
    "韩队：……滚。"
    "他滚了。三天后，复查单上多了一枚章。韩队的章。"
    "处分下来：退学。通报里用了“迷途知返”，转头把“实验器材损坏”的账也记在他头上。"
    "陈朗拿着通报看了一遍，看完折成四折，塞进兜里。"
    voice "voice/ch27_chen/ch27_chen_2187_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "器材我没损坏。"
    "韩队：我知道。"
    voice "voice/ch27_chen/ch27_chen_2188_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那你不改？"
    "韩队：改不了。通报是给别人看的。"
    voice "voice/ch27_chen/ch27_chen_2189_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那给谁看的是真的？"
    "韩队：给我看的。"
    "我追到他老家。火车倒了三趟，最后一段是拖拉机。城中村的巷子里飘着骨头汤的味道，一家面馆，招牌写着“陈记”。"
    $ vn3_scene("bg noodle_shop_day")  # [vn3-wire]
    "招牌的字是陈朗写的。“陈”字最后一笔翘起来——和他所有的字一样，横画上挑的习惯是学不来的。"
    "陈朗围着围裙出来，看见我，愣了三秒，喊了一嗓子。"
    $ vn3_show_cg("cg21")  # [vn3-cg] cg21
    $ persistent.vn3_cg.add("cg21")  # [vn3-cg] cg21
    voice "voice/ch27_chen/ch27_chen_2190_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默？！坐坐坐，吃面！"
    "里屋传来咳嗽。陈小满趴在门口，脖子上的纱布还没拆线。"
    "陈小满：默哥！狼哥哥！你的尾巴呢？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "收着。见人才收。"
    "陈小满：那我什么时候算“人”？"
    voice "voice/ch27_chen/ch27_chen_2192_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "等你拆线。拆了线咱们去看他露尾巴。真的，我作证。"
    "陈小满：你作证不算。你老说真的。"
    voice "voice/ch27_chen/ch27_chen_2193_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我说真的就是真的！"
    "陈小满：那你上次说带我去看海呢？"
    voice "voice/ch27_chen/ch27_chen_2194_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……那不是没钱嘛。"
    "我坐下了。小满的手腕上还留着住院的胶布印。"
    "面馆的墙上贴着一张画，蜡笔的。画着一家四口，手拉手，一个都没画耳朵。"
    "陈朗说那是小满画的。小孩的抽象。"
    "我看得懂——她见过他们收尾巴的样子。"
    "画的角落有一行歪歪扭扭的字：哥哥们都不怕。"
    voice "voice/ch27_chen/ch27_chen_2195_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "手术做完了，差两万。我白天跑腿晚上洗碗，再攒半年。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "差两万，我这儿有。"
    voice "voice/ch27_chen/ch27_chen_2197_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不要。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch27_chen/ch27_chen_2199_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你的钱是查案的钱。我用了，你就少一条路。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你攒。"
    voice "voice/ch27_chen/ch27_chen_2201_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我攒。我攒得快。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你那天为什么顶罪？"
    voice "voice/ch27_chen/ch27_chen_2203_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……我说了我是被逼的。但你们不信啊。那我就让你们信一次错的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "我现在信了。"
    voice "voice/ch27_chen/ch27_chen_2205_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "晚了。不过——面管够。"
    "陈朗把一碗牛肉面推过来，汤是宽的。"
    $ vn3_hide_cg("cg21")  # [vn3-cg] cg21
    "两碗宽汤冒着热气，小满趴在角落本子上写写画画。"
    "我吃面的时候，陈朗在后厨跟父亲吵起来了——父亲让他别跟“查案的学生”来往。"
    voice "voice/ch27_chen/ch27_chen_2206_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "他替我扛过白板！你懂白板吗？不懂就少说！"
    "父亲：你少跟那些人来往，咱家经不起。"
    voice "voice/ch27_chen/ch27_chen_2207_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "经不起也得经。我这条命是人家捡回来的。"
    "吵完他出来，脸上没事人一样，给我的碗里又添了一勺汤。"
    voice "voice/ch27_chen/ch27_chen_2208_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我爸嘴硬。他昨天还问我，你那个同学吃不吃辣。"
    "门框上钉着一把旧钥匙，编号还看得清：K-07。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "器材室的钥匙你留着？"
    voice "voice/ch27_chen/ch27_chen_2210_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "招财。跟我一样，以前用错了地方，现在用对了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你还开门吗？"
    voice "voice/ch27_chen/ch27_chen_2212_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不开。挂着就行。挂着提醒我，别再瞎开。"
    "第二天早上，我系上了围裙。围裙上印着“陈记”两个字，字是陈朗的手写体，印歪了。"
    voice "voice/ch27_chen/ch27_chen_2213_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "歪了好看。正了像连锁店。"
    "开业第一天，第一位客人是方远。他来吃面，吃完在桌上留了一枚U盘，标签：022。面钱付了双倍。"
    voice "voice/ch27_chen/ch27_chen_2214_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "多的算装修费。"
    voice "voice/ch27_chen/ch27_chen_2215_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "装修费不用给，给也行。你给双倍，我就当你夸我。"
    voice "voice/ch27_chen/ch27_chen_2216_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我没夸你。"
    voice "voice/ch27_chen/ch27_chen_2217_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "双倍就是夸。"
    "第三天，老教练来了。他把自行车停在门口的树边，车筐里的麻绳换成了两袋面粉。"
    "老教练：一碗宽的。少放辣。"
    "陈朗端上去，碗底压着一个信封。"
    "老教练：这是什么？"
    voice "voice/ch27_chen/ch27_chen_2218_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "学费。三期，还差最后一期。"
    "老教练把信封推回来，推得很轻。"
    "老教练：我说过，停了。"
    voice "voice/ch27_chen/ch27_chen_2219_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你说停，是你的事。我还，是我的事。"
    "老教练看了我一会儿，把信封收进兜里，没再推。吃完面，我把钱留下，多留了五块。"
    "老教练：面钱。五块是下次的。"
    "他骑车走了，车链子响，响得很匀。"
    "——我的记事本（最后一页）：面馆，五点半开门。招牌“陈”字上挑。墙上的画，四个哥哥，没有耳朵，“哥哥们都不怕”。小满复查单，韩队的章。022号，方远的装修费。他说“面管够”。老教练的学费，最后一期还清；他多留五块，算下次的。"
    jump ch28_chen

label sc_26d44e65_CH27_SONG____:
    label ch27_song:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg hospital_ward_day")  # [vn3-cg]
        $ vn3_bgm("memory")  # [vn3-wire] bgm:memory
    $ item_novel_kept = 1
    $ know_novel = 1
    "宋辞的胃在手术台上切了三分之一。医生说，再晚一个月，就不用切了。"
    "手术前夜，他把稿子的电子版密码发给了方远，把纸质版的藏点写给了我。藏点写的是三个坐标——食堂第三根柱子、图书馆“保留”座、活动室画的背板。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你把稿子藏在三个地方？"
    voice "voice/ch27_song/ch27_song_2221_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "赌一个能活下来。三个地方，总有一个我亲手再摸得到。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "要是三个都没了？"
    voice "voice/ch27_song/ch27_song_2223_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就重写。反正我记得。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "记得多少？"
    voice "voice/ch27_song/ch27_song_2225_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "记得每一个字是怎么来的。字怎么来的，比字本身好记。"
    "他醒来开口第一句话，问的是稿子在哪儿。"
    "护士：醒了先喝水。"
    voice "voice/ch27_song/ch27_song_2226_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "水等会。稿子。"
    "护士把水杯放下，从枕头底下摸出一样东西——那支铅笔。护士说，推进手术室之前，他自己攥着它，攥到进麻醉。"
    voice "voice/ch27_song/ch27_song_2227_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "笔尖呢？"
    "护士：笔尖没断。"
    voice "voice/ch27_song/ch27_song_2228_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那就好。"
    "住院的日子，我每天去念小说。念到《灯下黑》第四章，宋辞抬手打断。"
    $ vn3_show_cg("cg22")  # [vn3-cg] cg22
    $ persistent.vn3_cg.add("cg22")  # [vn3-cg] cg22
    "稿纸摊在被子上，我坐在床边念给他听，他一直看着窗外。"
    voice "voice/ch27_song/ch27_song_2229_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这一章预言错了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哪错了？"
    voice "voice/ch27_song/ch27_song_2231_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我写过“有个人会在这里倒下”。倒下的人是我，这条写对了。可我没写倒下之后——"
    "他停了很久。窗外一只麻雀落上栏杆。"
    voice "voice/ch27_song/ch27_song_2232_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我没写你们都回来了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你现在写。"
    voice "voice/ch27_song/ch27_song_2234_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我写的小说预言都不准了。因为我不想写你了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你写点开心的。"
    voice "voice/ch27_song/ch27_song_2236_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "好。下一本叫《灯下不黑》。主角是六个傻逼。"
    "他把止痛药的剂量写在小说稿纸的天头上。身体和书稿，用同一张纸记账。"
    voice "voice/ch27_song/ch27_song_2237_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这样好。翻稿子的时候顺便看见药量，忘了就补。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "医生让你记？"
    voice "voice/ch27_song/ch27_song_2239_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "医生让我记。我记在稿纸上，是因为稿纸我一定翻。"
    "他翻到第四章，把手里的铅笔削尖。"
    $ vn3_hide_cg("cg22")  # [vn3-cg] cg22
    voice "voice/ch27_song/ch27_song_2240_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这一章我改了个地方。“倒下的人，手先撑地”——这次，手底下垫了个人。有人伸手，就接住了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "接住了。"
    voice "voice/ch27_song/ch27_song_2242_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "嗯。接住了。"
    "出院那天，他把一支新铅笔塞进我兜里。"
    voice "voice/ch27_song/ch27_song_2243_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "旧的那支在你那儿，账也记在你那儿。这支是新账——哪天我倒下了，你替我写结尾。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你自己写。"
    voice "voice/ch27_song/ch27_song_2245_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我写不动的时候，你写。写完署我的名。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "署你的名，我写的算谁的？"
    voice "voice/ch27_song/ch27_song_2247_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "算我们俩的。你写的那部分，笔画会抖。"
    "半年后《灯下黑》加印三次。签售会上有人问他预言准不准。"
    voice "voice/ch27_song/ch27_song_2248_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "准。读者骂我的，都是准的。"
    "有个读者追问：扉页那六个傻逼，第六个是谁？"
    voice "voice/ch27_song/ch27_song_2249_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "在门口站着的那个。"
    "读者：他为什么不进来？"
    voice "voice/ch27_song/ch27_song_2250_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他不进来，是因为他觉得自己是保安，不是主角。"
    "签售会门口，林渊站了一下午。帽檐压得很低，没进去。"
    "签售结束，编辑打电话来，说下本想约连载。"
    voice "voice/ch27_song/ch27_song_2251_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "约可以。三个条件——不许催更，不许改结尾，不许问结尾写完没有。"
    "编辑：最后一个条件是什么意思？"
    voice "voice/ch27_song/ch27_song_2252_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "意思是，结尾写完那天，我可能不在了。"
    "电话那头的编辑沉默了很久。"
    "编辑：……那我不催。但我等着。"
    voice "voice/ch27_song/ch27_song_2253_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "行。都等着。"
    "挂了电话，他把手机放在枕头边，翻了个身，脸朝墙。"
    voice "voice/ch27_song/ch27_song_2254_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "林默。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "在。"
    voice "voice/ch27_song/ch27_song_2256_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我这本书，你替我留着第一本。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "留着。"
    voice "voice/ch27_song/ch27_song_2258_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "别包书皮。包了就看不见字了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不包。"
    voice "voice/ch27_song/ch27_song_2260_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "还有一件事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说。"
    voice "voice/ch27_song/ch27_song_2262_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "扉页那六个名字，第六个别改。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "改成什么？"
    voice "voice/ch27_song/ch27_song_2264_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "改成“保安”也行。别改成“朋友”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch27_song/ch27_song_2266_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "朋友会被抹掉。保安不会。"
    "——我的记事本（最后一页）：病房407。铅笔护士替他收着，麻醉前攥着的。藏稿三个坐标——食堂柱子、“保留”座、画的背板。药量写在天头，身体和稿子记一本账。新书目录第一页六个名字，第六个是我哥。三个条件——不许问结尾写完没有。"
    jump ch28_song

label sc_13fe9e15_CH27_FANG_____:
    label ch27_fang:  # 📍 标记点
        $ vn3_stage_reset()  # [vn3-wire]
        scene black with vn3_black_trans(0.45, 0.0, 0.45)  # [vn3-cg]
        $ renpy.pause(0.6)  # [vn3-cg]
        $ vn3_scene("bg lab_room_night")  # [vn3-cg]
        $ vn3_bgm("investigate")  # [vn3-wire] bgm:investigate
    $ flag_fang_backup = 1
    $ flag_fang_hands = 1
    "方远把颈绳上的U盘换成两枚新编号那天，进的不是医院，是机房。"
    voice "voice/ch27_fang/ch27_fang_2267_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "020，010。019原盘在机房，017在我家，016在打印店归档柜。加颈绳上这两枚，五份。"
    if not flag_fang_backup:
            "他顿了顿。“本来该是六份。差的那份，就是案子定不干净的原因。”"
    if flag_fang_knows_brother:
            "方远补了一句：“哥那边也有一份清单。两边的编号，现在对得上。”"
    "和前几桩一样，这个案子收尾得并不算干净。"
    if flag_fang_backup:
            "校长判了十年。从犯的线往上够不着——卷宗在教育局那一层，锁着。"
    if not flag_fang_backup:
            "校长判了三年。判得轻，因为链条在最后一环断了。"
    "方远把一台攒好的新机器推到我面前，等着他开口。"
    voice "voice/ch27_fang/ch27_fang_2268_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "要不要查到锁着的那一层？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "查到算谁的？"
    voice "voice/ch27_fang/ch27_fang_2270_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "算许闻的。算李砚的。算那两间玻璃房子里的编号。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "查到了，谁签字？"
    voice "voice/ch27_fang/ch27_fang_2272_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "纸签字。人不签。"
    "成立秘密调查社之前，方远先立了三条规矩，写在打印店的墙上："
    "一、数据编号不重复，账不重算。二、别人的数据，一格都不覆盖。三、查到的东西，只进纸和盘，不进嘴。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "第三条什么意思？"
    voice "voice/ch27_fang/ch27_fang_2274_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "查到的可以写，不能吹。吹出去的查不回来。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那要是有人问呢？"
    voice "voice/ch27_fang/ch27_fang_2276_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "问就说不知道。不知道不是撒谎，是没到说的时候。"
    "医院复查那天，许闻瘦了一圈，走路要扶墙。他看见方远，站住，从病号服口袋里摸出一样东西。"
    "许闻：显示器……还给你。螺丝我也都收着。"
    "方远接过来，很久没说话。羽毛塌下去，又慢慢立起来。"
    voice "voice/ch27_fang/ch27_fang_2277_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "电脑我装回去了。就差你这两个月的记录。"
    "许闻：那算我请假。"
    voice "voice/ch27_fang/ch27_fang_2278_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "请假要写假条。"
    "许闻：我补。"
    voice "voice/ch27_fang/ch27_fang_2279_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "补了我就记上。"
    "旧电脑装好开机，桌面壁纸还是初中毕业合影——方远把壁纸设回了原样。"
    voice "voice/ch27_fang/ch27_fang_2280_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "别人的数据，一格都不覆盖。这是他教我的第一课。"
    "许闻：我没教过你。"
    voice "voice/ch27_fang/ch27_fang_2281_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "你说过一句。你说“别把我的桌面弄乱”。"
    "许闻：那算教？"
    voice "voice/ch27_fang/ch27_fang_2282_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "算。"
    "他把许闻的旧电脑摆在打印店最里面的位置，接了个标签：001号机。不联网。"
    "许闻出院那天也来了。方远把一件东西交给他——一沓打印纸。"
    voice "voice/ch27_fang/ch27_fang_2283_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "从你断档那天起，一天一条。替你写的。三百八十七天，一条没落。"
    "许闻翻了翻，翻到最后一条。最后一条写的是：“许闻回来了。本记录终止，编号保留。”许闻捧着那沓纸，手抖得纸张窸窣作响。"
    "许闻：……你这人，真闷。"
    voice "voice/ch27_fang/ch27_fang_2284_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "嗯。你当初也是这么说的。"
    "许闻：我当初说的是“你这人真怪”。"
    voice "voice/ch27_fang/ch27_fang_2285_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "一个意思。"
    "两个人把显示器抱回打印店。秘密调查社没挂牌，没名册，抽屉里只有一把备用钥匙和一杯凉掉的奶茶。"
    "第一个月，他们把近十年的转学档案扫了一遍。第二个月，方远在旧数据里认出三个眼熟的名字。"
    voice "voice/ch27_fang/ch27_fang_2286_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "我们U盘里到底有多少东西？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你说呢。"
    voice "voice/ch27_fang/ch27_fang_2288_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "够我们查到退休。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "退休是四十七岁。"
    voice "voice/ch27_fang/ch27_fang_2290_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那得加U盘。"
    "他把020插进机器。屏幕亮起来，映出两个人。"
    "新编号还没贴上去，他把 U 盘举到灯底下看了一眼。"
    "关店前，方远把编号003从颈绳上摘下来，擦干净，挂回挂钩最高的一格。"
    "挂钩旁边贴着一张标签：勿动·许闻位。"
    "“许闻位”旁边多了一张新标签：勿动·李砚位。挂钩还空着——004原来那枚已经从方远家撤下，归进机房备份；空位留给李砚的电子档。"
    voice "voice/ch27_fang/ch27_fang_2291_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "这枚退休了。它记得许闻是从什么时候开始不见的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "新来的会记得我们查到哪了。"
    voice "voice/ch27_fang/ch27_fang_2293_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那必须的。编号不重复，账不重算。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "004什么时候能挂上？"
    voice "voice/ch27_fang/ch27_fang_2295_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "等他的电子档回来。电子档回来，人就快回来了。"
    "——我的记事本（最后一页）：三条规矩贴墙上。001号机，不联网，壁纸是初中合影。替他写的记录，387天，最后一条“编号保留”。勿动位：许闻、李砚，004留空。他说“查到退休”。我算了一下，退休是四十七岁。他说那得加U盘。"
    jump ch28_fang

label sc_21fce514_CH28_TRUE___:
    label ch28_true:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_true")  # [vn3-progress] 结局记录 end_true
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg noodle_shop_day")  # [vn3-wire]
        $ vn3_bgm("ending_true")  # [vn3-wire] bgm:ending_true
    $ persistent.vn3_true_seen = True
    "活动室，电磁炉占了两张桌子。锅是学生会仓库借的，借条上写着“活动经费，会长批”——周叙走前批的最后一张条。"
    "条子压在锅底下，油溅上去，把“会长”两个字浸得发亮。"
    "周叙回来了三天。转学手续办完，他在新学校请了假，坐了半天的长途车，进门先看锅。"
    voice "voice/ch28_true/ch28_true_2296_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这锅……是拿我批的条借的？"
    voice "voice/ch28_true/ch28_true_2297_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "不然呢。你人都走了，条还在。"
    voice "voice/ch28_true/ch28_true_2298_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "条在，账就在。"
    "他把外套脱了，挂在椅背上，挂法和在位时一样。"
    "陈朗抢肉，筷子快得看不清；宋辞抢不过，端着碗绕到锅另一侧偷喝汤；林渊把黑色机械键盘抱在腿上护着，怕汤溅上去；方远捧着碗坐在旁边，羽毛炸成一团。"
    $ vn3_show_cg("cg18")  # [vn3-cg] cg18
    $ persistent.vn3_cg.add("cg18")  # [vn3-cg] cg18
    voice "voice/ch28_true/ch28_true_2299_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "谁往锅里放香菜的！香菜汤导电！"
    voice "voice/ch28_true/ch28_true_2300_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "香菜是我放的。补铁。"
    voice "voice/ch28_true/ch28_true_2301_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "补铁不能放锅里补。"
    voice "voice/ch28_true/ch28_true_2302_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那放哪儿补？"
    voice "voice/ch28_true/ch28_true_2303_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "放你碗里。"
    voice "voice/ch28_true/ch28_true_2304_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我的碗在你键盘底下。"
    "方远把键盘挪开半寸，挪完自己先笑了。"
    "林渊站在活动室门口，帽子拎在手里。"
    voice "voice/ch28_true/ch28_true_2305_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "动静小点，隔壁在晚自习。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "哥，进来一起吃。"
    voice "voice/ch28_true/ch28_true_2307_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "我在执勤。"
    "他在门口站了足足十秒，最后还是开了口。"
    voice "voice/ch28_true/ch28_true_2308_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "……算了。"
    "他把门带上，反手把“执勤中”的牌子翻了个面——翻到“暂时离开”。"
    "椅子挪过去，锅中间空出一块。宋辞把最后一碗汤推给陈朗，陈朗把最后一片肉夹给宋辞，两个人推了三个回合，肉掉在了方远的主板旁边。"
    voice "voice/ch28_true/ch28_true_2309_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "肉别放我主板上。"
    voice "voice/ch28_true/ch28_true_2310_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那放哪儿？"
    voice "voice/ch28_true/ch28_true_2311_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "放我碗里。"
    voice "voice/ch28_true/ch28_true_2312_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你碗里都是香菜。"
    voice "voice/ch28_true/ch28_true_2313_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "……那放锅里。"
    "两台炉子都开的时候，一锅红汤一锅白汤。宋辞只吃白的，白汤里连一片辣子都不许落。"
    voice "voice/ch28_true/ch28_true_2314_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你吃白汤跟喝水一样。"
    voice "voice/ch28_true/ch28_true_2315_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我胃切了三分之一。喝水总比喝辣强。"
    "合照是定时拍的。六个人，一口锅，一桌围巾。"
    $ vn3_hide_cg("cg18")  # [vn3-cg] cg18
    "快门响的时候，陈朗的筷子正伸过来，宋辞的耳朵竖着，方远的羽毛还炸着，周叙手里没有笔，林渊站在最边上，半个身子在画外。"
    "照片洗出来，六个人凑着看了一圈。"
    voice "voice/ch28_true/ch28_true_2316_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "构图不行。把我拍瘦了。"
    voice "voice/ch28_true/ch28_true_2317_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我明明在夹肉！你们看我的筷子！筷子呢？！"
    voice "voice/ch28_true/ch28_true_2318_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "别找了。相机不吃肉。"
    voice "voice/ch28_true/ch28_true_2319_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "相机吃光。"
    "我把这张照片压在记事本的最后一页。"
    "压好之后，我在照片背面写了一行日期。纸上的事，才作数。"
    "陈朗凑过脑袋，跟着看了一眼。"
    voice "voice/ch28_true/ch28_true_2320_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "写日期有什么用？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "有用。以后忘了今天是哪天，翻回来就有。"
    "写完，我数了数照片上的人头。六个。一个不少。"
    "我把照片往灯下挪了挪，对着照片又从头数了一遍。"
    "散场的时候，宋辞把锅底那点汤倒进自己碗里，倒得很干净。"
    voice "voice/ch28_true/ch28_true_2322_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "汤不能剩。"
    voice "voice/ch28_true/ch28_true_2323_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "为什么？"
    voice "voice/ch28_true/ch28_true_2324_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "剩了就像还有人来。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_3f4bfedf_CH28_BAD_____:
    label ch28_bad:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_bad")  # [vn3-progress] 结局记录 end_bad
        $ vn3_stage_reset()  # [vn3-wire]
        hide bg with vn3_black_trans(0.4, 0.0, 0.001)  # [vn3-wire]
        $ vn3_scene("bg hospital_night")  # [vn3-wire]
        $ vn3_bgm("ending_bad")  # [vn3-wire] bgm:ending_bad
    "活动室的锁换了，钥匙在学生会。窗台上的灰没人擦。"
    "门口的保安也换了人。新来的那个不认得我，拦了我一下，问找谁。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "找我自己。"
    "保安：自己不能找自己。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那我就找这扇门。"
    "保安盯着我看了两秒，才侧身让开。粉笔字“方远住院，勿扰”被雨水洇掉一半，剩“方远住”三个字。像一句没说完的话。"
    "我用袖子把“方远住”三个字擦干净了。擦到一半停住，把“住”字留下了。"
    "陈朗的短信停在那一晚。我翻回去看了很多遍。"
    "“我摸鼻子真是鼻炎。”短信里没有表情，句号后面也再没有别的话。"
    "小满的电话我也没回拨过。第二通打来是在周五晚上，响了两声就断了——像是被大人拿走了手机。"
    "我后来托人打听，知道了两件事：小满的手术做了，很成功；陈朗在邻省的物流园扛包，工钱日结。"
    "知道就够了。我知道，再多问一句，就会有人顺着线找过去。"
    "我把怀表放在桌上。表还在走，秒针的声音在空屋里很响。"
    "我坐在陈朗以前坐的位置。椅子上有一道划痕，是陈朗用钥匙刻的，刻的是一个“陈”字，最后一笔上挑。"
    "我要找的那个人，在另一座城市的高墙里。要找的那条线，烧在一月八号的闷响里。"
    "我翻开记事本，写了一行，又划掉。写的是“下周去看”，划掉的原因是——去看谁，哪个都去不了。"
    "我在本子上改到最后，留下来的那一行只剩一句：下周三，回学校。"
    "学校里还有两把锁的柜子。柜子里还有一本速写本。管道还没画完。"
    "我去开柜子。钥匙还是那把，锁芯有点涩，转了两次才开。"
    "速写本在第一层，封面有一层薄灰。翻开，管道画到一半，笔触停在纸的中间，像画的人忽然被叫走了。"
    "我把速写本放进书包，又放回去，又拿出来。最后我放回原处，把柜门关上，锁好。"
    "我站在走廊里，听了一会儿。走廊尽头的水房在滴水，隔四秒一滴。我开始数。数到第八十七滴，转身下楼。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_10550366_CH28_ZHOU____:
    label ch28_zhou:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_zhou")  # [vn3-progress] 结局记录 end_zhou
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg classroom_day", [bg_push_slow])  # [vn3-wire]
        $ vn3_bgm("lonely")  # [vn3-wire] bgm:lonely
    "五年后，九月，另一座城市的中学。开学典礼的广播在放进行曲——和运动会那天一样的曲子。"
    "门口站着个戴围巾的年轻老师，教数学。牌子上的名字不是周叙。"
    "牌子上写的名字是“周衡”，和原来一个姓，名换了。"
    "我在栏杆外站了很久，直到那人也看见我。"
    "周叙走过来，第一句话不是问他怎么找到的。"
    voice "voice/ch28_zhou/ch28_zhou_2327_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "这次里面是空的。不信你拆。"
    "围巾递过来。内侧的布套是空的——连一枚U盘都没有。"
    "我捏了捏布套，捏到布套的边角，那里有一点硬。"
    voice "voice/ch28_zhou/ch28_zhou_2328_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "线头。缝的时候没缝平。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "缝了多久？"
    voice "voice/ch28_zhou/ch28_zhou_2330_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "三个晚上。第一晚缝歪了，拆了重来。"
    voice "voice/ch28_zhou/ch28_zhou_2331_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "现在没有编号了。查案那几年结束了，这是我妈想让我过的日子。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "结束了？"
    voice "voice/ch28_zhou/ch28_zhou_2333_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "查案结束了。别的没结束。"
    "他指了指教学楼三楼。窗户里，一个学生的座位空着，桌上留着半瓶没喝完的水。"
    voice "voice/ch28_zhou/ch28_zhou_2334_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "又一个。老规矩？"
    "我把怀表从兜里摸出来。凸起硌着掌心，还是那个形状。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "老规矩。"
    "老规矩的第一条：纸上的事，才作数。周叙从讲义里抽出一张打印的座位表，递过来。座位表是空的——姓名栏全空，只有学号。"
    voice "voice/ch28_zhou/ch28_zhou_2336_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "学生名字不给你。你查别的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "行。我查“别的”。"
    voice "voice/ch28_zhou/ch28_zhou_2338_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "你怎么不问为什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你会说。"
    voice "voice/ch28_zhou/ch28_zhou_2340_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "名字给你，你就得去找人。找人，人就可能不见。学号不会不见。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "学号也会被删。"
    voice "voice/ch28_zhou/ch28_zhou_2342_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "所以我印了三份。两份在别处。"
    "两个人的账，又记到了同一张纸上。周叙把讲义夹回胳膊底下，夹的时候，手指在讲义边缘敲了一下——敲一下就停，没敲第二下。"
    "我把这个小动作看在眼里，没有说话。临走之前，我忽然想起一件事。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "陈朗还欠你一顿炸鸡。"
    voice "voice/ch28_zhou/ch28_zhou_2344_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "他清了。去年给我寄了一箱，辣条的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "三无辣条？"
    voice "voice/ch28_zhou/ch28_zhou_2346_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "有厂名有厂址，三有辣条。他现在管质检。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他管质检，那厂子完了。"
    voice "voice/ch28_zhou/ch28_zhou_2348_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "厂子没完。他把不合格的全退回去了，退得老板见他就躲。"
    "我笑出了声。周叙没笑，但他把围巾往上提了提——提的动作，和藏东西的那五年一模一样。"
    "现在里面是空的。他提围巾，只是天冷了。我转身走出几步，又回过头来。"
    "周叙还站在门口，手里拿着那张座位表，风把纸吹得翻了一角，他用手压住。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_26aca51_CH28_CHEN___:
    label ch28_chen:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_chen")  # [vn3-progress] 结局记录 end_chen
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg noodle_shop_day")  # [vn3-wire]
        $ vn3_bgm("warm")  # [vn3-wire] bgm:warm
    "陈记面馆，五点半开门，十一点收摊。"
    "小满的复查单贴在收银台后面。瓣膜长好了，医生的字潦草，“痊愈”两个字很清楚。复查单旁边贴着一张手写的价目表，最后一行是“哥哥手擀面：时价”。"
    "时价的意思是——看小满心情。心情好，免费。"
    "我端盘子。陈朗掌勺，颠勺的姿势和跑四百米一样，尾巴甩得汤都不洒。"
    voice "voice/ch28_chen/ch28_chen_2349_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "阿默！三号桌两碗宽汤！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你上次也说的是两碗，人家要的是三碗。"
    voice "voice/ch28_chen/ch28_chen_2351_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……那四碗！真的，四碗！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "四碗端过去，人家吃不完要退。"
    voice "voice/ch28_chen/ch28_chen_2353_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "退就退。我宁可多做，不能少做。"
    "小满趴在柜台上看作业，铅笔头咬得全是牙印。"
    "陈小满：默哥，狼真的冬眠吗？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "不冬眠。"
    "陈小满：那你冬天最忙？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "嗯。冬天最忙。"
    "陈小满：为什么？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "冬天路滑，丢的人不好找。"
    "陈小满想了想，把作业本翻到新的一页，写了一行字：冬天路滑。小满写完这行字，抬起了头。"
    "陈小满：那我以后当警察。"
    voice "voice/ch28_chen/ch28_chen_2357_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "在后厨喊：当警察先写作业！"
    "陈小满：我写的就是作业！"
    "墙上的蜡笔画换成了新的——还是四个哥哥，还是没有耳朵，只是多了第五个人，围着围裙，手上画了一把勺子；那第五个人就是我。"
    "陈朗出来擦桌子，看见画，站着看了一会儿。"
    voice "voice/ch28_chen/ch28_chen_2358_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "小满，你怎么把阿默画得这么高？"
    "陈小满：他高啊。"
    voice "voice/ch28_chen/ch28_chen_2359_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我矮？"
    "陈小满：你矮，但你力气大。"
    voice "voice/ch28_chen/ch28_chen_2360_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "这话我爱听。再说一遍。"
    "陈小满：不说了。说多了就不值钱了。"
    "打烊以后，两个人蹲在门口数钢镚。陈朗把手术欠的最后一张借条烧了，火星子蹦到围裙上。"
    voice "voice/ch28_chen/ch28_chen_2361_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "下一步，攒钱把招牌换成灯箱的。开到许闻他们学校门口。有家面馆盯着，那学校不敢再“丢人”了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "面馆盯学校，你这是开分店还是设卡？"
    voice "voice/ch28_chen/ch28_chen_2363_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "都是！真的，都是！"
    "钢镚在铁盒里响。这个理由笨得完全像他。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "灯箱要多少钱？"
    voice "voice/ch28_chen/ch28_chen_2365_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "三千八。我现在有一千二。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "差两千六。"
    voice "voice/ch28_chen/ch28_chen_2367_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "差两千六也不借你的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch28_chen/ch28_chen_2369_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你的钱是查案的钱。我上次说过了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那你攒。"
    voice "voice/ch28_chen/ch28_chen_2371_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我攒。我一天攒三十，三个月。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "三个月差一点。"
    voice "voice/ch28_chen/ch28_chen_2373_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那四个月。四个月够。真的，够。"
    "收摊前，我把今天的流水记进本子。陈朗凑过来看了一眼。"
    voice "voice/ch28_chen/ch28_chen_2374_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "你连这个都记？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "跟你学的。把零的变成整的。"
    voice "voice/ch28_chen/ch28_chen_2376_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……对！零的什么都不是，整的能救命！"
    "这回他说这句“零的整的”，说的是面馆。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_6bc1cfd_CH28_SONG___:
    label ch28_song:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_song")  # [vn3-progress] 结局记录 end_song
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg hospital_ward_day", [bg_push_slow])  # [vn3-wire]
        $ vn3_bgm("memory")  # [vn3-wire] bgm:memory
    "签售季过完，宋辞回医院复查。407的病床撤了，换成一间朝南的诊室，窗台上摆着新书的样张，第六次加印。"
    "样张摞得很整齐，最上面一本压着一张便签：赠407，别拿走。"
    "复查结果很好。医生说，再养两年，能吃火锅。"
    voice "voice/ch28_song/ch28_song_2377_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "两年后谁涮锅给我涮？"
    "医生：你那五个兄弟。"
    voice "voice/ch28_song/ch28_song_2378_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "六个。"
    "医生：……行，六个。"
    voice "voice/ch28_song/ch28_song_2379_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "六个数不清，说明你没认真听我说话。"
    "医生：我认真听的是你的胃。"
    voice "voice/ch28_song/ch28_song_2380_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "那你说，胃怎么样。"
    "医生：胃比嘴老实。"
    "宋辞把样张递给我，翻开扉页。"
    voice "voice/ch28_song/ch28_song_2381_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这版改了一个字。“傻逼们”前面加了“可爱的”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "出版社同意的？"
    voice "voice/ch28_song/ch28_song_2383_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "我半夜给编辑发的邮件。他说，行吧，反正销量在这。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那下次加“亲爱的”？"
    voice "voice/ch28_song/ch28_song_2385_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "不加。加多了就不像骂人了。"
    "我念样张给他听。念到第七章，宋辞抽出枕头底下自己那支铅笔，在页边写字。"
    voice "voice/ch28_song/ch28_song_2386_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这里改成——“那个戴围巾的，其实没走。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "周叙看了会怎么想？"
    voice "voice/ch28_song/ch28_song_2388_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "他会来对质。他那个人，看见自己被写进小说，一定要来问“我哪句是真话”。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你怎么答？"
    voice "voice/ch28_song/ch28_song_2390_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "都是真话。顺序是我的。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "顺序改了，还算真话？"
    voice "voice/ch28_song/ch28_song_2392_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "算。真话本来就是散的，是我把它排成了一行。"
    "窗台上的麻雀又落下来了。宋辞的耳朵尖支起来，追着它看。"
    voice "voice/ch28_song/ch28_song_2393_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "下一本，写保安。一个不说话的保安，弟弟每天路过他的岗亭。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "保安有名字吗？"
    voice "voice/ch28_song/ch28_song_2395_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "没有。名字一写，就有人要查他。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "结局呢？"
    voice "voice/ch28_song/ch28_song_2397_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "结局在我本子最后一页。还空着——不过快了。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "快了是多久？"
    voice "voice/ch28_song/ch28_song_2399_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "等我哪天写累了，就写结尾。"
    "样张页边留着一行铅笔字：留给结局的，从来不空。"
    "临走，宋辞把一样东西推给我——一枚书签，纸是稿纸裁的，上面抄了一行字。"
    "“纸上的事，才作数。落款：教你这句话的人。”"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你落款自己？"
    voice "voice/ch28_song/ch28_song_2401_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "这话是我说的。你替我传下去就行。"
    "我把书签夹进记事本，夹在这一页。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_23c83299_CH28_FANG___:
    label ch28_fang:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_fang")  # [vn3-progress] 结局记录 end_fang
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg print_shop_day")  # [vn3-wire]
        $ vn3_bgm("day")  # [vn3-wire] bgm:day
    "调查社最后还是挂了牌——挂在一间打印店的里间，门牌写着“方远数据恢复”。"
    "门牌是我写的。“方远”两个字写得很方，“数据恢复”四个字写得像人。"
    voice "voice/ch28_fang/ch28_fang_2402_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "为什么我的名字写得方？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你的名字本来就方。"
    voice "voice/ch28_fang/ch28_fang_2404_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "那“数据”为什么像人？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "数据是你养的。"
    "柜台里的帮手把一枚新U盘推过台面，方远伸手接住，转手抛给我。"
    $ vn3_focus("linmo")  # [vn3-cg] cg23 期间不登台、不出名牌
    $ vn3_show_cg("cg23")  # [vn3-cg] cg23
    $ persistent.vn3_cg.add("cg23")  # [vn3-cg] cg23
    "台面上四枚U盘排成一排，旁边摞着一沓没归档的纸。"
    $ vn3_hide_cg("cg23")  # [vn3-cg] cg23
    voice "voice/ch28_fang/ch28_fang_2406_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "023。编号接着排。里面是近五年的教育系统招投标记录，洗过三遍。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "台账呢？"
    voice "voice/ch28_fang/ch28_fang_2408_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "在你兜里。纸质的东西不会被远程删掉，这是你教我的。"
    "店里只有两张桌子，一台服务器，一台老风扇。风扇吹得他羽毛一层层翻。"
    voice "voice/ch28_fang/ch28_fang_2409_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "许闻下周复查。李砚的画具我匿名寄回了美术社。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "匿名？"
    voice "voice/ch28_fang/ch28_fang_2411_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据可以署名。好事不行。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "为什么？"
    voice "voice/ch28_fang/ch28_fang_2413_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "署了名，好事就变成人情。人情要还。"
    "“许闻位”的挂钩旁边多了一张新标签：勿动·李砚位。挂钩还空着——留给004，李砚的电子档。"
    "004的挂钩下面压着一张字条：画具归还日，挂画。"
    "我把U盘插进机器。进度条爬起来，两个人盯着屏幕，谁都没说话。"
    "风扇转着。进度条走到97%%的时候，方远忽然开口。"
    voice "voice/ch28_fang/ch28_fang_2414_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "下一份，查谁？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "查谁不重要。先查“谁不想让我们查”。"
    "方远把这句话记在了本子上。记完，他在后面补了一行小字。"
    voice "voice/ch28_fang/ch28_fang_2416_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "补充条款——查到的，先给纸，再给盘，最后才给我们自己看。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "你这是第三条规矩的注脚。"
    voice "voice/ch28_fang/ch28_fang_2418_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "规矩会长大。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "长到几条为止？"
    voice "voice/ch28_fang/ch28_fang_2420_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "长到不用加为止。"
    "进度条走到100%%。方远把屏幕转向我，屏幕上是一张表，表的最后一列写着三个编号：001，002，004。"
    voice "voice/ch28_fang/ch28_fang_2421_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "001有了，002有了。004空着。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "空着就等着。"
    voice "voice/ch28_fang/ch28_fang_2423_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "等多久？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "等到电子档回来。"
    voice "voice/ch28_fang/ch28_fang_2425_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "电子档要是回不来？"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "那就让纸先回来。"
    "——便签贴在服务器上：本店歇业时间＝营业时间。"
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_27574ab5_CH28_HIDDEN____:
    label ch28_hidden:  # 📍 标记点
        $ vn3_unlock_chapter("ch28")  # [vn3-progress] 章节解锁 ch28
        $ vn3_unlock_ending("end_hidden")  # [vn3-progress] 结局记录 end_hidden
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg library_day", [bg_push_slow])  # [vn3-wire]
        $ vn3_bgm("ending_hidden")  # [vn3-wire] bgm:ending_hidden
    "活动室。白板上贴着一张教育局大楼的平面图，旁边钉着七张便签。"
    "平面图是林渊画的——用的还是气象记录纸。气压曲线的背面，画满了门和窗。"
    voice "voice/ch28_hidden/ch28_hidden_2427_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "门的位置我核过三遍。窗是估的。"
    voice "voice/ch28_hidden/ch28_hidden_2428_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "窗估错了怎么办？"
    voice "voice/ch28_hidden/ch28_hidden_2429_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "估错了就从门进。门少，窗多。"
    "宋辞的新本子摊在正中间，翻开第一页，上面只有五个字：第一案：教育局长。"
    voice "voice/ch28_hidden/ch28_hidden_2430_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "字写得比我作业还工整。"
    voice "voice/ch28_hidden/ch28_hidden_2431_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "立案要工整。"
    voice "voice/ch28_hidden/ch28_hidden_2432_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "那我的跑腿记录要不要工整？"
    voice "voice/ch28_hidden/ch28_hidden_2433_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "你的跑腿记录只有三个字。"
    voice "voice/ch28_hidden/ch28_hidden_2434_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "哪三个？"
    voice "voice/ch28_hidden/ch28_hidden_2435_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "“跑了。”"
    voice "voice/ch28_hidden/ch28_hidden_2436_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "……我下次写详细点。"
    voice "voice/ch28_hidden/ch28_hidden_2437_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "把三份备份按序号排开：016在打印店，019原盘在机房，010在他颈绳上。"
    voice "voice/ch28_hidden/ch28_hidden_2438_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "数据齐了。差一条活口。"
    "方远说完，把“活口”两个字圈了一圈。"
    voice "voice/ch28_hidden/ch28_hidden_2439_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "活口不是人。是没被删掉的文件。"
    voice "voice/ch28_hidden/ch28_hidden_2440_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "文件还能是活口？"
    voice "voice/ch28_hidden/ch28_hidden_2441_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "没被删干净的就是活口。它自己会说话。"
    "林渊从门口进来，帽子摘了，拿在手里。"
    voice "voice/ch28_hidden/ch28_hidden_2442_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "韩队批了协查。条件只有一个——不许再有学生失踪。"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "他信我们？"
    voice "voice/ch28_hidden/ch28_hidden_2444_linyuan.ogg"  # [vn3-wire]
    $ vn3_focus("linyuan")  # [vn3-wire]
    linyuan "他信的是账。账对得上，他就批。"
    "周叙从外地回来那天没提前说。他把一份家谱复印件放在桌上：沈仲文的儿子，去年转进一所民办学校，学籍是空的。"
    voice "voice/ch28_hidden/ch28_hidden_2445_ziyu.ogg"  # [vn3-wire]
    $ vn3_focus("ziyu")  # [vn3-wire]
    ziyu "空学籍。和许闻当年的记录断口，一个格式。"
    "方远把两份记录并排钉上墙。两颗钉子，这次一样高。"
    voice "voice/ch28_hidden/ch28_hidden_2446_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "一样高说明什么？"
    voice "voice/ch28_hidden/ch28_hidden_2447_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "说明同一个人干的。"
    "宋辞在本子第一页的五个字下面，画了一条横线。"
    voice "voice/ch28_hidden/ch28_hidden_2448_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "第二章，写空学籍。"
    voice "voice/ch28_hidden/ch28_hidden_2449_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "第一章写完了？"
    voice "voice/ch28_hidden/ch28_hidden_2450_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "第一章是贺明远。写完了，交出去了。"
    "我合上本子，把怀表放在正中间，凸起朝上。"
    "散会之前，陈朗举起了手。"
    voice "voice/ch28_hidden/ch28_hidden_2451_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "我有分工要求！"
    $ vn3_focus("linmo")  # [vn3-wire]
    vn3_linmo "说。"
    voice "voice/ch28_hidden/ch28_hidden_2453_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑腿归我！所有跑腿！谁也别跟我抢，真的，这是我的强项！"
    voice "voice/ch28_hidden/ch28_hidden_2454_songci.ogg"  # [vn3-wire]
    $ vn3_focus("songci")  # [vn3-wire]
    songci "跑腿跑丢了怎么办？"
    voice "voice/ch28_hidden/ch28_hidden_2455_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "跑丢了就吹哨子！三短一长！"
    "他把哨子从兜里掏出来——编号006的那枚，方远当年发的那枚。他留到了今天。"
    voice "voice/ch28_hidden/ch28_hidden_2456_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "哨子还能响？"
    voice "voice/ch28_hidden/ch28_hidden_2457_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "能。我天天吹。"
    voice "voice/ch28_hidden/ch28_hidden_2458_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "天天吹会坏。"
    voice "voice/ch28_hidden/ch28_hidden_2459_chenlang.ogg"  # [vn3-wire]
    $ vn3_focus("chenlang")  # [vn3-wire]
    chenlang "坏了再要一个。你的编号还有空位吗？"
    voice "voice/ch28_hidden/ch28_hidden_2460_fangyuan.ogg"  # [vn3-wire]
    $ vn3_focus("fangyuan")  # [vn3-wire]
    fangyuan "有。006、007都挂上了。011还空着，是下一个要挂上去的位置。"
    "六个人围着桌子。窗外天还亮着，这一回，没有人站在门外不进来。白板右上角，我写了四个字：灯下不黑。"
    $ vn3_focus("linmo")  # [vn3-cg] cg24 期间不登台、不出名牌
    $ vn3_show_cg("cg24")  # [vn3-cg] cg24
    $ persistent.vn3_cg.add("cg24")  # [vn3-cg] cg24
    "桌上摊着纸页和夹板，六个人各自坐定，白板笔的笔帽还没扣上。"
    "写完他退后一步，看了看。四个字旁边，他添了一行小字：“第一案，立案人：我们。”"
    $ vn3_hide_cg("cg24")  # [vn3-cg] cg24
    $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_188bd73a_CH27_____:
    label ch_dispatch:  # 📍 标记点
        $ vn3_unlock_chapter("ch27")  # [vn3-progress] 章节解锁 ch27
    if persistent.vn3_true_seen and flag_believe_fang and flag_fang_backup and flag_song_injured and know_scarf and know_pen and know_nose and know_abstract and know_watch and know_note and know_menu and know_wrist and know_edu_bureau:
        jump ch27_hidden
    elif flag_believe_fang and flag_fang_backup and flag_song_injured:
        jump ch27_true
    elif flag_believe_zhou and flag_suspect_chen:
        jump ch27_bad
    elif commit_zhou and (flag_lin_guarantee or flag_zhou_takes_pc) and flag_zhou_front:
        jump ch27_zhou
    elif commit_chen and flag_chen_backed and flag_chen_secret and flag_victims_first and not flag_suspect_chen:
        jump ch27_chen
    elif commit_song and (item_novel_kept or know_novel):
        jump ch27_song
    elif commit_fang and flag_fang_backup and flag_fang_hands and not flag_fang_icu:
        jump ch27_fang
    else:
        jump ch27_neutral
    label ch27_neutral:
        $ vn3_stage_reset()  # [vn3-wire]
        $ vn3_scene("bg activity_empty")  # [vn3-wire]
        $ vn3_bgm("coda")  # [vn3-wire] bgm:coda
        "我没站到任何一边。案子停在原地，没人再往前推。"
        "警察来过两趟，问的都是同样的问题。第三趟没来，第四趟也没有。"
        "周叙的会长当到期末，见了我还是点头，只是点头的幅度比以前小。"
        "陈朗调了座位，搬到靠窗那一列，中间隔着三张桌子。"
        "宋辞把账本收进抽屉，钥匙挂在脖子上，那三栏谁也没再提。"
        "方远的画展办在县文化馆，展签上没写学校，也没写我们的名字。"
        "我把观察笔记从头翻了一遍。人物、地点、物证、时间，四栏都满着，唯独没有一栏写我自己。"
        "那天傍晚我在活动室坐到熄灯。锁门时把窗台上的粉笔头拿走，揣进兜里。"
        "第二天早上又放回去，摆回原来的位置，斜着，跟没人动过一样。"
        "课照上，卷子照发。公告栏换了新一期的喜报，我的名字在倒数第二行。"
        "这一页我也记了。合上本子才看见最后一页背面有一行很早以前的自批：先看清楚，再决定。"
        "我看了很久，没划掉，也没补写。"
        "看清楚这件事我做完了。决定那件事，我一直往后拖。"
        "拖到所有人都走了，拖到这本账再没人要看。"
        "我关掉最后一盏灯，带上门。楼道的安全出口亮着绿光，照见台阶上一层没扫干净的彩纸屑。"
        $ vn3_bgm_stop(1.5)  # [vn3-wire] bgm:ending-out
        return
    return  # 场景结束（防 Ren'Py 落穿串场景）

label sc_39e682bc______label__splashscreen_:
    jump splashscreen
    return  # 场景结束（防 Ren'Py 落穿串场景）