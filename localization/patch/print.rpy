# Words inside the artwork are set as text, not baked into a second set of
# game images. Preserve the original sprite names, sizes and layering.
init 960 python hide:
    import json
    with renpy.file("gggb_zh/print.json") as f:
        printed = json.load(f)

    def quote(n):
        return printed[str(n)]

    def box(width, height, label, size, color="#28212c", bg=None, align=0.5, bold=False, gap=0,
            outline=None, valign=0.5, layout="greedy"):
        layers = []
        if bg is not None:
            layers.append(Solid(bg) if isinstance(bg, basestring) else bg)
        if label:
            layers.append(Text(label, font="gggb_zh/NotoSansSC-Regular.ttf", size=size,
                slow=False, substitute=False, color=color, bold=bold, text_align=align,
                xalign=align, yalign=valign, xmaximum=width, language="unicode",
                layout=layout, line_spacing=gap, outlines=outline or []))
        return Fixed(*layers, xminimum=width, xmaximum=width, yminimum=height, ymaximum=height)

    def set_art(name, *args):
        renpy.image(name, Composite((1280, 720), *args))

    def over(name, *args):
        set_art(name, (0, 0), "images/"+name+".png", *args)

    def paper(name, x, y, width, height):
        # Sample an unprinted strip at the same height to retain paper shading.
        return Transform(Crop((x, y, 2, height), "images/"+name+".png"), size=(width,height))

    for name, caption in (("oneweeklater", "一周后……"), ("6monthslater", "半年后……"), ("oneyearlater", "一年后……")):
        set_art(name, (0, 0), Solid("#000"), (0, 255), box(1280, 136, caption, 72, "#fff"))

    last = box(510, 151, "剧　终", 84, "#fff", "#ff4cb0", bold=True,
               outline=[(2, "#aa205f", 0, 4), (3, "#5c0a39b0", 0, 9)])
    over("the_end2", (385, 285), last)
    over("the_end3", (385, 285), last,
        (442, 158), box(382, 46, "乖乖女学坏记", 23, "#ffe9f5", bold=True, outline=[(1, "#811442", 0, 2)]),
        (419, 599), box(441, 49, "感谢你在 Patreon 支持本作", 20, "#fff", "#ff4cb0", bold=True, outline=[(1, "#8a164f", 0, 2)]))
    over("wheelcard", (674, 348), box(377, 48, "轮盘会所　·　私人会员俱乐部", 22, "#f4d588",
        paper("wheelcard", 671, 348, 377, 48)))

    # The social feed is a set of photos, some of them separate from the
    # counters. Preserve the handles and the little blue heart.
    def likes(count, x=550, y=512):
        return (x, y), box(135, 24, count+" 个赞", 15, "#15548a", "#fff", align=0.0, bold=True)

    for value, tags in (
        ("3", "instag1"), ("6", "instag2"), ("35", "instab1"), ("169", "instab2"),
        ("69", "instajess"), ("332", "instat"),
        ("552", "instabk1 instabk2 instabk1t instabk2t"),
        ("1,032", "instajes2b instajes2bt instajes2g instajes2gt"),
        ("998", "extrainstabk1t"), ("1,102", "extrainstabk2 extrainstabk2t"),
        ("3,745", "barinstab barinstag"), ("3,710", "selfv11s"), ("2,710", "selfv11g selfv11sb"),
        ("1,710", "selfv11gb"), ("4,211", "instanogood instanosexy instanothug"),
        ("7,632", "v13instab"), ("6,632", "v13instag"),
        ("10,228", "v15instab"), ("9,228", "v15instag"),
        ("12,423", "v23instaashroom v23instaashroom2 v23instajes v23instanewhouse")):
        for name in tags.split():
            over(name, *likes(value))
    for name in ("instav12good", "instav12sexy", "instav12thug"):
        over(name, *likes("5,512", 547, 516))
    over("ericinsta1", *likes("32", 571))
    over("instabeach", *likes("6,132", 556))
    over("instastolen", (568, 105), box(143, 31, "辣妹榜", 16, "#15548a", "#fff", align=0.0, bold=True),
         *likes("5,176"))
    over("phonev81", *likes("1,849", 537, 515))
    over("phonev82", *likes("2,149", 537, 515))
    # In one original branch both swimsuits use the same tag. Its caption
    # must follow the suit selected in the preceding scene.
    renpy.image("extrainstabk1", ConditionSwitch(
        "getattr(renpy.store, 'bk2', False)", "extrainstabk2",
        "True", Composite((1280,720), (0,0), "images/extrainstabk1.png", *likes("998"))))
    for idx, value in enumerate(("7,602", "8,602", "9,602"), 1):
        set_art("v14instalikes"+str(idx), *likes(value, 551))
    for tail in ("bimbo", "good", "sexy", "whore"):
        value = "2,459" if tail == "bimbo" else "1,332"
        over("vendinsta"+tail, (469, 620), Transform(box(130, 27, value+" 个赞", 19, "#15548a",
             "#fff", align=0.0, bold=True), rotate=5.2, rotate_pad=False))

    # Desktop chat, including the partly hidden windows under photo previews.
    for n in range(2,8):
        jack = n < 6
        panes = [(800, 195), box(189, 35, quote(2460 if jack else 18989), 13, "#16161e", "#fff", align=0.0, gap=-2),
                 (840, 250), box(164, 36, quote(2462 if jack else 18990), 13,
                 "#16161e", "#e1eeff", align=0.0, gap=-2)]
        if n in (2, 6):
            panes.extend([(747, 134), box(124, 26, "杰克" if jack else "艾瑞丝", 17, "#fff", "#3b5998", align=0.0),
                          (747, 438), box(167, 26, "输入消息……", 13, "#747f91", "#fff", align=0.0)])
        else:
            panes.extend([(779, 134), box(32, 26, "", 0, bg="#3b5998"),
                          (780, 438), box(131, 26, "输入消息……", 13, "#747f91", "#fff", align=0.0),
                          (286, 55), box(223, 12, "照片　－　Windows 照片查看器", 9, "#24394b", "#97b4ce", align=0.0),
                          (281, 71), box(174, 16, "文件　打印　电子邮件　刻录　打开", 9, "#253c51", "#eaf2fa", align=0.0)])
        over("pc"+str(n), *panes)
    over("cyber0", (757,125), box(126,26,"埃里克",17,"#fff","#3b5998",align=0.0),
        (811,185), box(180,36,quote(42133),15,"#16161e","#fff",align=0.0),
        (851,241), box(157,36,quote(42135),15,"#16161e","#e1eeff",align=0.0),
        (757,429), box(165,26,"输入消息……",13,"#747f91","#fff",align=0.0))

    # The three cards are being judged on their typography. Leave each
    # signature in its original typeface and translate the profession.
    over("design1", (364,238), box(361,59,"会计师",39,"#fff","#546e3e",bold=True))
    over("design2", (362,312), box(366,49,"会　计　师　事　务　所",18,"#432546",paper("design2",314,312,366,49)))
    over("design3", (409,301), box(326,53,"私 人 会 计 师",26,"#2a4652",paper("design3",761,301,326,53)))
    over("normanfb",
        (548,72), box(149,8,"搜索人名、地点或事物",7,"#657284","#fff",align=0.0),
        (892,68), box(26,14,"首页",8,"#fff","#3b5998"),
        (873,88), box(28,11,"现在",8,"#3b5998","#e9ecf3",align=0.0),
        (873,195), box(28,12,"出生",8,"#7990b9","#e9ecf3",align=0.0),
        (555,235), box(168,25,"诺曼·伯格曼",13,"#171721","#fff",align=0.0),
        (802,242), box(32,10,"发消息",8,"#171721","#f8f9fa"),
        (470,262), box(144,33,"Facebook 设计师 · UVA 校友\n现居加州旧金山\n来自华盛顿州埃德蒙兹",9,"#364669","#f1f2f6",align=0.0,gap=-1),
        (466,296), box(67,13,"个人资料",9,"#405e91","#fff"),
        (618,297), box(175,13,"好友 124　　 照片 60　　 地图 89",9,"#405e91","#fff",align=0.0),
        (464,323), box(177,16,"状态　　照片　　地点　　生活纪事",9,"#405e91","#fff"),
        (465,341), box(182,22,"在想些什么？",10,"#657284","#fff",align=0.0),
        (571,370), box(48,13,"好友",9,"#405e91","#f2f2f2"),
        (622,371), box(27,11,"发布",8,"#fff","#5270a8"),
        (486,398), box(134,20,"诺曼·伯格曼　约一小时前",9,"#27374e","#fff",align=0.0),
        (466,423), box(178,16,"又是在办公室的一天",10,"#171721","#fff",align=0.0),
        (692,324), box(79,17,"最近动态",10,"#405e91","#f1f2f6",align=0.0),
        (722,353), box(128,25,"砖头真棒",10,"#171721","#fff"),
        (722,389), box(128,25,"我爱面包",10,"#171721","#fff"),
        (670,424), box(141,21,"更多近期动态",9,"#405e91","#fff",align=0.0),
        (692,453), box(169,18,"好友　　　　　　　　　查看全部",9,"#405e91","#f1f2f6"))

    for n, model in enumerate(("普通乔", "坏小子", "曼丁哥之王"), 1):
        over("dildo"+str(n),
            (566,69), box(157,16,"搜索：阴茎环、穿戴式玩具、跳蛋",10,"#a1211e","#fff",align=0.0),
            (724,70), box(40,15,"搜索",10,"#fff","#ef5300"),
            (782,70), box(77,15,"0 件（$0.00）",10,"#a1211e","#fff"),
            (411,95), box(474,19,"情趣玩具　 束缚　 润滑用品　 情趣内衣　 畅销款　 振动器　 优惠　 帮助",12,"#fff","#cc1378",bold=True),
            (409,115), box(241,14,"首页 ＞ 情趣玩具 ＞ 假阳具 ＞ 仿真款",10,"#ad242a","#fff",align=0.0),
            (409,131), box(268,32,"“"+model+"”仿真阳具",20,"#b4272c","#fff",align=0.0,bold=True),
            (423,432), box(230,24,"鼠标悬停可放大图片",11,"#9f2531","#fff"),
            (691,234), box(182,105,"鸡乐天堂推荐搭配\nLovehoney 缎面抽绳袋　$4.99\nLovehoney Fresh 玩具清洁剂\n3.4 液量盎司　$12.99\nSystem JO H2O 水性润滑液\n4 液量盎司　$14.99",11,"#9f2531","#fff",align=0.0),
            (692,346), box(91,24,"加入购物车",13,"#fff","#df3814",bold=True),
            (810,347), box(59,23,"加入心愿单",11,"#bd1666","#fff"),
            (691,381), box(182,64,"现货　·　国内配送\n满 $60 免普通运费（3 至 5 天）\n满 $100 两日达免邮，特快运费 $24.95\n工作日美东时间 15 点前下单当天发货",10,"#9f2531","#fff",gap=0),
            (724,451), box(147,28,"比你男朋友更好用",13,"#a1211e","#fff",bold=True))
    for n in (1,2):
        over("v31pc"+str(n),
            (391,104), box(336,9,"首页　　会员　　模特专区　　商城　　玩具　　性健康　　数据　　站点　　中文",7,"#ccc","#050505"),
            (472,119), box(21,12,"搜索",8,"#acacac","#323232"),
            (520,119), box(145,12,"部视频……",8,"#acacac","#323232",align=0.0),
            (729,120), box(30,10,"上传",8,"#fff","#2c2c2c"),
            (764,120), box(36,10,"升级会员",8,"#111","#f9a11b"),
            (872,118), box(56,14,"登录　注册",8,"#eee","#111"),
            (396,138), box(519,15,"首页　　　成人视频　　　分类　　　直播　　　成人影星　　　约炮　　　社区　　　照片与动图",9,"#fff","#0e0e0e"),
            (391,459), box(378,21,"极品无脑骚货小狐狸，迷上了黑人的大鸡巴",13,"#fff","#111",align=0.0,bold=True))

    # Beach feature. The photos that depend on the player's choices are
    # layered on top of this double spread by the original show statements.
    for name in ("magbase1","magbase2"):
        over(name,
            (133,37), box(351,66,"盛 夏 绯 闻，火 热 爆 料！",25,"#fff","#d8588b",bold=True),
            (459,120), box(153,371,
                "热播相亲秀里，人见人爱的{color=#ba175a}杰克{/color}也忙里偷闲，跑去海边度假了！\n\n可别以为他是一个人去的。瞧瞧他身边，围着的可都是{color=#ba175a}年轻漂亮的姑娘{/color}！",
                19,"#29212a",paper(name,457,120,153,371),align=0.0,gap=-2),
            (48,592), box(562,97,
                "杰克可真会玩，到哪儿都招女人喜欢。挑姑娘的眼光更是没得说，左拥{color=#961448}金发辣妹{/color}，右抱{color=#961448}红发美人{/color}！",
                20,"#2f1726",paper(name,41,592,562,97),align=0.0,gap=-1),
            (679,74), box(197,368,
                "我们可好奇了：{color=#ba175a}她们到底是谁？{/color}普通朋友，还是另有隐情？\n\n这会影响{color=#ba175a}杰克在节目里的地位{/color}吗？还是说，下回上节目，他会带上其中一位？\n\n看来要等夏天过完才能见分晓。姑娘们，{color=#ba175a}你们怎么看？{/color}",
                18,"#29212a",paper(name,658,74,197,368),align=0.0,gap=-2))
    # Set each line at its own angle inside the printed speech balloons.
    def sticker(w, h, text, size, angle, fill="#d8588b"):
        return Transform(box(w,h,text,size,"#fff",fill,bold=True,gap=-1,layout="subtitle"),
                         rotate=angle,rotate_pad=False)

    for tail in ("bk1", "bk2", "bk1top", "bk2top"):
        if tail.endswith("top"):
            over("mag1"+tail, (58,119), sticker(100,22,"火辣现场！",15,-25),
                 (47,131), sticker(150,23,"姑娘们脱上衣了！",15,-25))
        over("mag2"+tail, (1063,646), sticker(81,30,"天哪！",21,-11),
             (1028,671), sticker(167,20,"他俩在干什么？！",16,-11))
        over("mag3"+tail, (853,415), sticker(71,18,"动手了！",14,8),
             (827,437), sticker(116,18,"瞧她多享受！",14,8))

    for name in ("mg2baseg", "mg2bases"):
        over(name,
             (302,0), box(798,50,"",0,bg="#cb8fc2"),
             (314,51), box(27,21,"",0,bg="#cf91c4"),
             (341,51), box(4,16,"",0,bg="#cf91c4"),
             (341,67), box(2,3,"",0,bg="#cf91c4"),
             (345,51), box(4,12,"",0,bg="#cf91c4"),
             (395,54), box(5,17,"",0,bg="#cf91c4"),
             (400,0), box(700,90,
                "昨晚电视台一爆料，各大媒体就争相报道市长的桃色丑闻。据说，这位有妇之夫竟拿公款叫高级应召女郎！看来政客也爱寻欢作乐。你怎么看？",
                18,"#461c46","#cb8fc2",align=0.0,gap=-1),
             (715,239), box(206,344,"".join(quote(n) for n in (54836,54837,54838,54839)),
                18,"#211731","#f8d8d8",align=0.0,gap=0),
             (1161,484), sticker(108,44,"头号明星奖",15,-25,"#ac7627"))
    for name in ("mg2g2","mg2s2"):
        over(name,(910,164), sticker(126,82,quote(54842),16,-21,"#ae2364"))

    # One layout for the printed cover and the downscaled TV reproduction.
    cover = Composite((494,689),
        (361,157), box(114,149,"{size=19}他们最近\n在忙什么？{/size}\n今夏鲜少露面的\n明星大起底",13,"#2c2429","#fff4f7",bold=True,gap=0),
        (375,307), box(101,130,"{size=19}性爱录像\n外泄！{/size}\n阿丽亚娜·斯莫尔\n私密床事曝光",11,"#282328","#ffe5ee",bold=True),
        (393,461), box(76,49,"头号猛男！\n探访杰克的\n健身房",11,"#1a2836","#a6e1eb",bold=True,gap=-1),
        (35,416), Transform(box(180,117,"{size=27}阿什莉\n格雷厄姆{/size}\n人称“小狐狸”",17,"#fff","#bd346c",bold=True,gap=-4),rotate=-8.5,rotate_pad=False),
        (23,525), Transform(box(256,31,"今夏最火辣的红发女郎！",17,"#211421","#f2ff16",bold=True),rotate=-8.5,rotate_pad=False),
        (32,606), box(153,50,"轻松几招，练出\n理想身材！",14,"#2c2222","#f2ff16",bold=True,gap=-2),
        (198,606), box(151,50,"极品帅哥能否到手？\n做个测试就知道！",14,"#2c2222","#f2ff16",bold=True,gap=-2))
    for name in ("v15magazine1g","v15magazine1b"):
        over(name, (411,13), cover)
    over("tvgossip1", (482,39), Transform(cover,size=(330,459)))
    over("tvgossip2", (485,39), Transform(cover,size=(332,464)))

    # The English background is a static mock-up that concatenates unrelated
    # answers. Use the answers from this run, just as the pull quotes do.
    press_pink = "#b22273"
    def intro_panel(text):
        return box(144,128,text,12,"#29262b","#fafafa",align=0.0,gap=-2)

    lead = "阿什莉，入夏前除了朋友几乎没人认识你。短短几个月，男女粉丝都被你迷住了。你觉得是为什么？最早让你出名的，是狗仔偷拍的那组你和杰克在海滩上的照片。"
    intro = ConditionSwitch(
        "getattr(renpy.store, 'topless', False) or getattr(renpy.store, 'sunjack', False) or getattr(renpy.store, 'screenjack', False)",
        intro_panel(lead+"那组照片可真够火辣的！"), "True", intro_panel(lead))
    partners = (
        "我们没在谈恋爱，也不只是朋友……算是炮友吧。是睡过几次啦，哈哈！",
        "就是朋友。偶尔一起出去玩，没别的。杰克那么忙，眼下恐怕没空谈恋爱！",
        "我们有几个共同的朋友，一起出去玩过几次，仅此而已。")

    def goal_text(text):
        return box(157,229,text,13,"#29262b","#f4f4f4",align=0.0,valign=0.0,gap=0)

    def career(*ids):
        return goal_text("".join(quote(n) for n in (87404,87405)+ids))

    goals = [ConditionSwitch(
        "getattr(renpy.store, 'nouni', False)", career(87415,87416,87417),
        "getattr(renpy.store, 'job', False)", career(87407,87409,87410),
        "True", career(87407,87412))]
    goals.extend(goal_text(answer) for answer in (
        "当然是出名、出人头地！谁没羡慕过那些演员、歌手、运动员？人人都想像他们一样，可圆梦的没几个。我想我已经走上这条路了。路是难走，越是值得争取的东西，越不容易到手。能让那么多人喜欢你、认可你，还有什么比这更好？",
        "当然是钱！买吃的、买车、付房租、度假，哪样不要钱？钱越多，能做的事也越多。有些好东西，没钱还真享受不起。说实话，一个有钱人，一个穷光蛋，让你挑一个谈恋爱，你挑谁？谁不想过得奢侈点？反正我想趁着能享受的时候好好享受。",
        "我觉得最重要的还是爱。谁不想有个人陪着，开心也好，害怕也好，都能跟对方说呢？家人、朋友也能给你爱，可大多数人还是想找个跟自己最合拍的人。有人爱你本来的样子，还把你看得比谁都重要，这多难得啊。",
        "还真不知道。我就走一步看一步，尽量让自己每天都过得开心。以后怎么样，我也会想，但不会想太多。朋友很重要，有钱、能养活自己也重要。我还在认识这个世界，也在认识自己，多试试才知道什么能让我开心。"))
    sex = (
        "最重要的嘛，对方鸡巴得大，哈哈！好多人都说大小不重要。抱歉，得泼你一盆冷水了。大小可太重要了！好多人就是不肯说实话。也不光是做起来更舒服，还有心理上的刺激。一见到大鸡巴，我们就更兴奋。做的时候就不用说了，光是给人口交，也是鸡巴越大，吹起来越过瘾！细节我就不说啦。",
        "我喜欢对方强势一点。知道自己要什么，敢说，也敢做，还有把握让我舒服。碰上这样的人，我就想尽办法讨好对方。对，我就喜欢对方掌握主动，稍微粗暴一点也不介意。",
        "我很喜欢跟女孩子做爱。那种细腻的感觉，跟男的做是尝不到的。我们知道怎么做舒服，凭直觉就能猜到对方想要什么、有什么感觉。女孩子的皮肤更柔软，身上的味道更甜……怎么说呢，女人的身体在我眼里就是特别美，特别性感！",
        "我觉得单纯上床是一回事，跟心爱的人做爱又是另一回事。当然是后者更好。那种满足不只是身体上的。要是你爱这个人，怎么说呢……那就完全是另一种境界了。至少我是这么觉得的。",
        "这问题太私人了……我不太想回答。只能说，跟大家一样，我也喜欢这些事。")
    intimacy = []
    for index, answer in enumerate(sex):
        intimacy.extend(["getattr(renpy.store, 'resp3"+chr(97+index)+"', False)" if index < 4 else "True",
                        box(154,229,answer,13,"#29262b","#f4f4f4",align=0.0,valign=0.0,gap=0)])
    for name in ("v16magazine1g","v16magazine1b"):
        over(name,
            (91,62), box(320,88,"{size=30}阿什莉·格雷厄姆{/size}\n{color=#272028}小狐狸　Foxxy{/color}",18,"#cf5685","#fff",bold=True,gap=-1),
            (94,150), box(315,52,"独家专访今夏最火辣的红发女郎，\n听听她怎么说！",15,"#352833","#fff",bold=True,gap=-1),
            (92,207), intro,
            (242,207), box(164,71,"{b}{color=#b22273}怎么认识杰克的？{/color}{/b}\n"+quote(87308),12,"#29262b","#fafafa",align=0.0,gap=-2),
            (242,278), box(164,20,"你和杰克究竟什么关系？",12,press_pink,"#fafafa",align=0.0,bold=True),
            (847,364), box(157,55,"你的人生目标是什么？\n什么对你最重要？",14,press_pink,"#f4f4f4",align=0.0,bold=True,gap=-1),
            (1019,364), box(154,55,"做爱的时候，\n你最喜欢什么？",14,press_pink,"#f4f4f4",align=0.0,bold=True,gap=-1),
            (1019,419), ConditionSwitch(*intimacy))
    for i,n in enumerate((90703,90711,90719)):
        set_art("v16magazine1resp1"+chr(97+i),
            (437,59), box(177,123,quote(n),17,"#fff",bold=True,layout="subtitle"),
            (242,298), box(164,39,partners[i],10,"#29262b","#fafafa",align=0.0,gap=-2))
    for i,n in enumerate((90732,90739,90751,90760,90771)):
        set_art("v16magazine1resp2"+chr(97+i),
            (648,360), box(177,123,quote(n),17,"#fff",bold=True,gap=-1,layout="subtitle"),
            (847,419), goals[i])
    for i,n in enumerate((90839,90852,90863,90872,90882)):
        set_art("v16magazine2resp3"+chr(97+i),
            (453,121), box(128,219,quote(n),19,press_pink,bold=True,layout="subtitle"))

    # The same label appears in the full-size ad and a small cutout.
    label_text = box(76,112,"阿什莉这骚货\n性感得要命，\n爱吸大鸡巴，\n也爱吃精液。\n这婊子贱透了，\n迟早要怀上\n金主爸爸的种！",9,"#694960","#f0dce8",bold=True,gap=1)
    for name in ("v23billboard2line","v23billboard2linebt"):
        over(name, (520,600), AlphaMask(Transform(label_text,size=(26,34)),
             Crop((520,600,26,34), "images/"+name+".png")))
    for tail in ("good","sexy","whore"):
        name = "v23billboard1"+tail
        over(name, (36,69), box(655,126,"神 秘 麦 克",82,"#d24f99",paper(name,21,69,655,126),
             bold=True,outline=[(2,"#fff1f8",0,-2),(2,"#a73578",0,6)]),
             (130,210), box(449,122,"干　金　酒",66,"#d24f99",paper(name,13,210,449,122),
             bold=True,outline=[(2,"#fff1f8",0,-2),(2,"#a73578",0,5)]),
             (624,532), label_text)
        name = "v23billboard2"+tail
        over(name, (648,30), box(542,116,"神 秘 麦 克",71,"#d24f99",paper(name,1211,30,542,116),
             bold=True,outline=[(2,"#fff1f8",0,-2),(2,"#a73578",0,6)]),
             (724,147), box(391,104,"干　金　酒",57,"#d24f99",paper(name,1211,147,391,104),
             bold=True,outline=[(2,"#fff1f8",0,-2),(2,"#a73578",0,5)]))
