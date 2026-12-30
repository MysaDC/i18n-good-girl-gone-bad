# Good Girl Gone Bad 1.2 — 简体中文。所有剧情节点沿用原版的名称和跳转。
# Three flags can be read by an early ending before the ordinary story
# reaches their assignments at script:158625, 171680 and 205257. Defaults
# also cover saves from before those assignments without resetting later ones.
default bully = False
default sugar3nat = False
default daveiris = False

init 950 python hide:
    import json
    import os

    with renpy.file("gggb_zh/interface.json") as ui_file:
        interface = json.load(ui_file)
    with renpy.file("gggb_zh/story.json") as story_file:
        story = json.load(story_file)

    script = renpy.game.script
    translations = script.translator.strings[None].translations
    translations.update(interface)

    # Two introductions use pink lettering on the pale pink dialogue box.
    # Match the nameplates when rendering, including in the history screen.
    for intro, original_ink, person in (("760", "#FF86C2", a), ("1198", "#FF0099", j)):
        caption = story["script"][intro]
        translations[caption] = caption.replace(original_ink, person.who_args["color"])

    for bold in (False, True):
        for italic in (False, True):
            config.font_replacement_map["DejaVuSans.ttf", bold, italic] = (
                "gggb_zh/NotoSansSC-Regular.ttf", bold, italic)

    # Corrections to speaker labels in this release. At 6353 the source
    # accidentally stores the first half of the narration as the speaker.
    speakers = {
        1228: "a", 4443: "a", 6353: None, 8189: "a", 8195: "a", 8643: "ir",
        10716: "j", 10718: "j", 10720: "j", 11485: "v",
        12841: "a", 12843: "a", 13081: "a", 18272: "ad", 18546: None,
        19328: None, 19342: None, 20162: "g", 22433: "j", 23832: "ad",
        26500: "dog", 27449: None, 27451: None, 28181: "v", 28183: "v",
        30470: "j", 37949: "v", 37951: "v", 37958: "v", 37960: "v",
        39329: "v", 39330: "a", 51868: "a",
        54702: "k", 54703: "a", 59725: "t", 61033: "a",
        64044: "a", 64154: "v", 64850: "v", 66555: "a", 66901: "v", 69133: "jo",
        79947: None, 82178: "a", 84537: "d",
        93600: "a", 93614: "a", 94778: None,
        96828: "am", 100154: "v", 104821: "a", 109465: "t",
        111841: "bubba", 111975: "bubba", 114247: "e",
        118916: "a", 118920: "a",
        119740: "j", 120365: "kv", 120367: "kv",
        121880: "a", 121882: "a", 121884: "a",
        125440: "js", 128389: "a", 128391: "a", 129425: "a", 138096: "k",
        146373: "e", 146500: "e", 146776: "e", 149150: "e", 149202: "e",
        150345: "g",
        153541: "en", 153543: "en", 155990: "kv", 157457: "a",
        159587: "rosa", 160478: "v", 160517: "v",
        162587: "a", 162667: "d", 162671: "d", 168864: "e",
        171234: "a", 171333: "a", 175224: "t", 175226: "t", 175230: "t", 175232: "t",
        180140: "kv", 180141: "kv", 185219: "d", 187424: "ceo", 187428: "ceo",
        189562: "d", 191134: "k",
        197230: "a", 197341: "a", 197669: "d", 197892: "d",
        201684: "ad", 205886: "en", 205959: "en", 219791: "a", 222352: "a",
        225491: "a",
    }
    dlc_speakers = {2710: "d"}
    corrections = {"script": speakers, "dlc": dlc_speakers}
    # 1.2 has ten references to undefined names. Match both the If node and
    # the original expression, including the one in the elif at line 231340.
    conditions = {
        45288: ("gowilson2 and wilsonver == False", "gowilson2 and wilsonover == False"),
        225466: ("breaksugarericuck", "breaksugarericcuck"),
        226402: ("jackslut", "jackwhore"),
        231330: ("davbebf", "davebf"),
    }
    for line in (198088, 198270, 198592, 198615, 198727, 198750):
        conditions[line] = ("evaarmt", "armt")

    # These lines are shared by routes with different prior experiences.
    # Select only the wording, never a jump, choice, flag or relationship.
    routes = {}
    guest_speakers = {
        107363: "j if pooljess else ir",
        107698: "v if pooleva else a",
        113044: "d if evaslut else v",
    }
    mv_only = story["script"]["98144"]
    press_only = story["script"]["98148"]

    def wording(what):
        item = routes.get(renpy.game.context().current)
        if not item or what != item[1]:
            return what
        line = item[0]
        state = renpy.store
        if line == "dlc:1303" and (state.bimbo or state.whore or state.thug):
            return "到了贾丝敏家，我俩兴致都好得很。"
        if line == 21189 and state.wcwilson:
            return "就那个叫威尔逊的，后来还跟保安动了手。记得吧？"
        if line == 26225 and not state.sexwilson:
            return "被他那么狠地折腾了一通，我脑子里真的什么都没了。"
        if line in (27256, 27257) and state.dadworkbook:
            if line == 27256:
                return "你上回不就来过我家了嘛……"
            return "那能一样吗？上回来的时候，咱俩还只是朋友呢。"
        if line == 27417 and not state.denywilsoneva:
            return "我没跟他们去。至于伊娃……之前闹成那样，我跟她早就做不成朋友了。"
        if line in (28144, 28145, 28146) and state.flirtdavegym and state.drawnaked:
            if line == 28144:
                return "就是有时候脾气有点怪，叫人猜不透。"
            if line == 28145:
                return "说起来，我对他还有好多不了解的地方。他本来就不太爱聊自己。"
            return "不过，今天他肯把话跟我说清楚，我心里还是挺感激的。"
        if line == 36985 and state.evaslut:
            return "就算去同一家健身房，能不能碰上也得看运气。"
        if line in (37147, 37149) and not state.evacopy:
            if line == 37147:
                return "上次考试那事，还得谢谢你。真让人逮着我抄答案，那可就完了。"
            return "再说你比我还抓瞎，抄了也没用，哈哈。不过你够朋友。"
        if line == 38456 and not state.massage2:
            return "我跟伊娃聊起了道格，也顺嘴提了提贾丝敏。"
        if line == 38457 and not state.datejack1:
            return "还跟她聊起了杰克，说起我下星期的打算。"
        if line == 39247 and state.wcwilson:
            return "要是那俩人不是人渣，或者那晚那混蛋压根就没盯上你，也就不会出这事了。"
        if line == 40007:
            if state.wcwilson:
                if state.wilsonno:
                    return "那个男人拿戴夫的安危威胁过我。我居然跟他上了床，以后还有什么脸见戴夫？"
                return "我居然跟那晚在夜店闹事的混混上了床，以后还有什么脸见戴夫？"
            if not state.wilsonno:
                return "那个男人跟戴夫动过手，还打了埃里克。我居然跟他上了床，以后还有什么脸见戴夫？"
        if line == 42146 and state.wait:
            return "最后，咱们说好试试开放式关系，你当时不也愿意吗？我想做的事，你自己不也想做吗？凭什么冲我发火？"
        if line == 50684 and not (state.kissevashower or state.eva4some):
            return "这是我第一次跟女孩子接吻。没想到会这么柔软，这么细腻，又这么撩人……"
        if line == 56118 and not state.eva4some:
            return "我跟威尔逊在一块儿的时候，你可就在我跟前呢。"
        if line in (56357, 56492) and not state.threesomenateric:
            return "其实，等埃里克回来，我跟娜特也可以陪他玩一次三人行嘛。"
        if line in (65588, 65601) and state.davecoma:
            if line == 65588:
                return "她是在让人看看，现在的她有多放得开……仿佛戴夫的事都抛在了脑后，再没什么能妨碍她寻欢作乐了。"
            return "毕竟，她之前背着戴夫偷吃，好不容易才下了决心要回头……"
        if line in (71842, 71844, 71847, 71854) and not state.dougbf:
            if line == 71842:
                return "哦，就说你也想跟他睡一回，好让他比比咱俩谁更爽的那段？"
            if line == 71844:
                return "听我说，对不起……我知道你俩还在来往……"
            if line == 71847:
                return "所以你就自告奋勇，要给他张开腿了。你可真够朋友啊。"
            return "可不管我跟道格算不算在谈恋爱，有人横插一脚，我还是很生气。"
        if line == 72455 and state.dougcheat:
            return "道格，我知道你背着我跟艾瑞丝上床了。这事我忍不了。"
        if line == 83298 and not state.daddinner:
            if state.ericdaddinner:
                return "我挑的是亚瑟带我来过的那家餐厅，在一家酒店的顶楼。"
            return "我挑了那家开在酒店顶楼的餐厅。"
        if line == 86521 and state.sugarover:
            return "她好像挺崇拜我的……看样子，我要是想说服她做点什么，应该也不难。"
        if line == 86644 and state.job:
            return "我还有份活要干，比在办公室里坐着刺激多了。"
        if line == 88031 and state.thug:
            return "算是吧。真要说害羞，头一回在电视上看见那支 MV 的时候，倒有那么一点。"
        if line == 88038 and state.thug:
            return "嗯，差不多吧……可后来看到剪出来的成片，连我自己都不知道该说什么好了。"
        if line in (92712, 92756) and not state.tongue:
            if line == 92712:
                return "我特意用舌尖轻轻一挑，擦过他的龟头下沿，戴夫身子一颤。"
            return "还特意用舌尖轻轻一挑，擦过他的龟头下沿，弄得他身子一颤。"
        if line == 97889 and state.davebf:
            return "不过想想，这样也许最好。万一让戴夫或是别的什么人发现了怎么办？我可不能冒这个险。"
        if line == 98140:
            if not state.gossip:
                return mv_only
            if not state.videoclip:
                return press_only
        if line == 102551 and not state.davebf:
            return "戴夫好像对那些盯着我看的男人有点戒心，只要有人想凑过来，他就摆出一副“她是跟我来的”的架势。"
        if line in (104373, 104374) and not (state.liveethan or state.livejessica or state.livealone):
            if line == 104373:
                return "想想看，我差一点就要搬出这个从小住到大的家了。感觉还挺怪的。"
            return "不过那天早上，我倒觉得神清气爽，浑身是劲，想看看往后还有什么好事在等着我。"
        if line in (107105, 107106) and not state.evaopen:
            if line == 107105:
                return "再说了，真要找个男的一起玩，说不定还能给咱俩添点花样呢。"
            return "我可没说今晚就会这样。不过万一呢……你也不会介意吧？"
        if line == 107362 and not state.pooljess:
            return "艾瑞丝笑了。那些露骨的夸奖，她显然很爱听。"
        if line in (108752, 108753, 108754) and state.pooljess and state.evaslut:
            if line == 108752:
                return "伊娃刚才就把上衣扔了。我还没来得及回答，她已经凑到了布巴跟前。"
            if line == 108753:
                return "还有我那份呢！"
            return "看见光着上身的伊娃，那帮男人又是一阵欢呼。"
        if line == 110795 and (state.car1 or state.car2):
            return "那场派对，我跟伊娃就这么提前退了场。"
        if line == 113349 and not state.wait:
            return "我叫你闭嘴！你倒还有脸说我？"
        if line in (113785, 113787, 131307, 131309, 131698, 131700, 132069, 132071) and not (state.tyronemuse or state.poolwatch):
            if line in (113785, 131307, 131698, 132069):
                return "那天我走得早，没看见那帮男人后来是怎么折腾艾瑞丝和杰西卡的。今天我倒是亲自尝到双插的滋味了。"
            return "那天我走得早，没看见那帮男人后来是怎么折腾艾瑞丝的。今天我倒是亲自尝到双插的滋味了。"
        # The separate outfit checks can play both versions of this exchange.
        if line in (114309, 114310, 114311, 114313, 114314) and state.whore:
            if line == 114309:
                return "我刚才都没敢细看，你这胸做得……天哪！"
            if line == 114310:
                return "够大吧？你光说抢眼，还没说喜不喜欢呢！"
            if line == 114311:
                return "反正……我都挪不开眼了！"
            if line == 114313:
                return "还有你那颗舌钉，我也忘不了。"
            return "是吧？好玩得很！"
        if line == 118913 and not state.honest:
            return "嗯，道格啊……"
        if line == 118916 and not state.doug4:
            return "我俩做过几次，玩得还挺疯的。"
        if line in (123090, 124150) and not state.evagf:
            return "我想起了伊娃，我最亲密的朋友……"
        if line == 126237 and state.jobfired:
            return "回家冲了个澡，我躺在房里歇了会儿。一想到还得去汉堡店打工，鼻子底下仿佛又有了那股炸薯条的油烟味。"
        if line in (126668, 126669) and state.gangwhore:
            if line == 126668:
                return "还有跟戴夫那次，他操我屁股的时候，我自己又塞了根假鸡巴。"
            return "那种滋味我也喜欢……可要换成两根真家伙，我恨不得现在就再来一次！"
        if line in (127574, 128084) and state.sexy:
            if line == 127574:
                return "看我穿成这样，戴夫有点吃惊。"
            return "看我穿成这样，伊娃似乎有点吃惊。"
        # In the open relationship route Dad can be the caller instead.
        if line in (127904, 137937, 137977) and state.cest:
            if line == 127904:
                return "哦，你说瑞安啊……出差那会儿，我跟他上床了。"
            if line == 137937:
                return "我猜，真让男朋友听见了，他搞不好还挺兴奋的，哈哈！"
            return "咱俩正做着呢，你还敢接电话！"
        if line in (129053, 133882) and (state.ashslut or state.sexjackv16 or state.nat3jack):
            return "我跟杰克又不是没睡过。我敢肯定，他很乐意再操我一回。"
        if line == 130408 and state.newwhore:
            return "上回在轮盘会所，你就露了底。你自己也想往那个深渊里跳。"
        if line in (133764, 133930, 133982) and not state.evagf:
            if line == 133764:
                return "那个，这事听起来可能有点怪，不过我跟伊娃最近一直在聊，想再找个女孩一起玩三人行……"
            if line == 133930:
                return "我跟伊娃想找个男人一起玩三人行。"
            return "我跟伊娃想找个男人一起玩三人行！"
        if line == 138625 and state.bimbo:
            return "我有多喜欢，你早就知道了吧！"
        if line == 139673 and state.job:
            return "要是连我这个骚员工也辞了职，以后谁钻到桌子底下给瑞安吹箫啊？"
        if line in (141362, 141363) and state.telldrugs:
            if line == 141362:
                return "以前这种时候，我还庆幸自己能靠毒品缓口气。"
            return "那时我就想过，真要离了那东西，我该怎么办？"
        # The earlier call about Iris preempts the invitation to broadcast.
        if line in (141793, 141795, 141796, 141799) and state.sugariris:
            if line == 141793:
                return "哎，宝贝，跟你商量个事儿。"
            if line == 141795:
                return "你不是在网上开直播吗？咱俩也一起播一回怎么样，嘿嘿。"
            if line == 141796:
                return "咱俩一起啊……"
            return "这还不好办吗？别让我的脸入镜就行了。"
        if line in (144709, 144712) and state.netoend:
            if line == 144709:
                return "你看，埃里克从索马里回来也有一阵子了……"
            return "我觉得自己这辈子都没像现在这么开心过。"
        if line in (147742, 147743, 147920, 147921, 148107, 148108) and not state.sugartrip:
            if line in (147742, 147920, 148107):
                return "最糟的是，我还跟他爸爸纠缠过！"
            return "他想让我给他当专属婊子……"
        if line in (147814, 147999):
            if state.sugarcrime:
                return "你走以后……我没跟谁好过。"
            if state.sugarslave or state.dadsex or state.sugartrip:
                return "你走以后啊……没什么好说的。我没跟别人上床。"
        if line == 150089 and state.sugariris and not state.sugarover:
            return "简直跟演动作片一样。"
        if line in (161646, 161657) and not (state.tyronemuse or state.bbcslut or state.poolwatch):
            if line == 161646:
                return "我知道上回派对上她就这么玩过。可没想到，她瞒着我，心里一直惦记着这事……"
            return "上回派对上伊娃就这么玩过。看来光玩那么一回，根本喂不饱她。"
        if line == 164243 and state.bimbo:
            return "你放心，哥几个都更喜欢你。就冲你那回在泳池边的辣劲儿，跟那个骚货摆一块儿，闭着眼我都挑你。"
        if line == 164334 and not (state.cheateric or state.cheat):
            return "我要背着埃里克，狠狠给他戴一回绿帽子了……"
        if line == 165733 and state.ethanplan:
            return "第二天一醒，我就想好好洗个澡，再吃点早饭。"
        if line in (166286, 166657) and not (state.sexy or state.whore or state.bimbo):
            return "嗯，我也跟他解释了，是你说我不用交钱的。可他不买账。"
        if line == 171122 and state.wcwilson:
            return "那晚在夜店要是让我逮着那个窝囊废，老子非宰了他不可！"
        if line in (172420, 172475) and not (state.sextyrone or state.tyronemuse or state.rejecttyrone or state.bbcorgy):
            return "那当然，要说床上功夫，她绝对算得上数一数二的。"
        if line == 172583 and state.jackbf:
            return "说到底，我就是不愿意背着杰克干这种事。"
        if line in (173380, 173381, 173398, 173399) and (state.tyronemuse or state.rejecttyrone or state.bbcorgy):
            if line in (173380, 173398):
                return "自从跟泰隆睡过，我心里就一直惦记着再来一回……"
            return "这回还有雨果一起，会是什么滋味？我越想越好奇，再也忍不住了。"
        if line == 177026 and not state.evabbc:
            return "是啊，跟雅各布嘛。"
        if line in (183555, 183558, 183562) and not (state.davehurt or state.davecoma):
            if line == 183555:
                if state.wcwilson:
                    return "戴夫爱我，拿我当宝贝。可我现在却让威尔逊那个混蛋把鸡巴深深插进了我身体里。"
                return "他爱我，拿我当宝贝。可我现在却让那个跟他打过架的男人，把鸡巴深深插进了我身体里。"
            if line == 183558:
                return "偏偏我睡的是威尔逊。要说戴夫会反对我跟谁上床，恐怕也就这一个了。"
            return "跟谁偷情不好，偏偏是威尔逊。再没比他更糟的人选了。"
        if line in (183573, 183580, 183583, 183587) and state.wcwilson:
            if line == 183573:
                return "我正背着埃里克偷情。偏偏又是那个男人，那晚在魅狐夜店，埃里克亲眼看着我跟他进了男厕所。"
            if line == 183580:
                return "他爱我，拿我当宝贝。可我现在却正被那个害我俩分过一次手的男人粗暴地操着。"
            if line == 183583:
                return "我现在睡的，恐怕偏偏是他唯一会反对的那个人。那个害我俩分过一次手的男人。"
            return "我偏偏挑了最不该偷情的对象。上回就为了这个男人，我把埃里克的心都伤透了。"
        if line in (184991, 222158) and not state.drawme2:
            if line == 184991:
                return "有件事还没告诉你……上回美术比赛结束以后，有家画廊联系我了。"
            return "那次美术比赛，还有在罗马的那段经历，都让他受益匪浅。"
        if line in (191056, 191057, 191058, 191059) and state.evagf:
            if line == 191056:
                return "那你呢？还在跟别人交往吗？"
            if line == 191057:
                return "没啊，我没跟别人交往，最近也没那个打算。"
            if line == 191058:
                return "不交男朋友，我也挺自在的。"
            return "没男朋友跟寂寞可不是一回事……我看你一点也不寂寞嘛！"
        if line == 192690 and state.bimbo:
            return "Carpe diem，对吧？"
        if line == 193275 and (state.evagf or state.jessgf):
            return "你刚才也告诉我们了，现在正跟一个姑娘交往……"
        if line == 193279 and not (state.ericbf or state.neto or state.jackbf or state.davebf or state.ryanbf or state.evagf or state.jessgf):
            return "不过，我跟杰克那样，跟正经谈恋爱是两码事。"
        # The other interview path skips the boyfriend's introduction.
        if line in (194152, 194889, 195378, 196113) and state.resp3c:
            if line == 194152:
                return "他看着比你大不少……你喜欢成熟男人？"
            if line == 194889:
                return "听说你跟男朋友高中就认识了，认真交往过的也只有他一个？"
            return "我们前不久才开始交往。这是在那之前拍的！"
        if line in (194785, 194793, 194804) and not state.pooldrugs:
            return "我差点脱口而出，说那场派对上还有人吸毒，大家都玩昏了头。话到嘴边，又咽了回去。"
        if line == 196435 and state.neto:
            return "你是想说，巴不得视频公开的人是我？可当初那视频明明只在你手里。"
        if line == 196751 and state.jackty3some:
            return "这是咱俩谈话之前的事，那之后我就没再背着你跟泰隆睡过！"
        if line == 196941 and state.camarthur:
            return "可是……他们放的那些，好多都是咱俩交往之前的事啊！"
        if line == 197218 and not state.pooldrugs:
            return "可那会儿你失踪了，我以为你凶多吉少。心里难受，就喝了那么多……"
        if line in (198651, 198694, 198695, 198697, 198699) and not state.poolparty:
            if line == 198651:
                return "不过，看到那些海滩照，我还真吓了一跳……"
            if line == 198694:
                return "嗯，去海边嘛……当时也没想那么多。"
            if line == 198695:
                return "去海边的事你倒是跟我说过，可没提你穿的是那样的泳衣……"
            if line == 198697:
                return "那天我光顾着玩，反正……现在看着是挺怪的。"
            return "嗯，就是在海边玩了玩，没什么的……"
        if line in (197898, 197936, 198564, 198699) and not state.pooldance:
            return "嗯，就是在派对上瞎玩，没什么的……"
        if line == 202766 and state.camjesskevin:
            return "嗯，说实话，那回是真跟人做了，不知道怎么就泄露出去，还上了电视！"
        if line == 202797 and state.breakupv30:
            return "小狐狸，现在有对象吗？"
        # After the office conversation the original keeps Ryan's ending.
        # Express her hopes for the future without undoing their separation.
        if line in (204318, 204319, 204357, 204360, 204361, 204366, 204371, 204376) and state.breakupv30:
            if line == 204318:
                return "跟瑞安刚在一起那会儿，我还想过，以后会不会就留在他身边，在这家公司干出一番事业。"
            if line == 204319:
                return "现在想想，至少工作上，只要我愿意，这条路应该还能走得通。"
            if line == 204357:
                return "我得彻底放下跟瑞安的那段感情了。"
            if line == 204360:
                return "我不想给瑞安打电话，也不想再见面解释什么。我怕闹得难看。"
            if line == 204361:
                return "我知道他看了多半会不高兴，可我还是发了条短信，告诉他我也想清楚了。"
            if line == 204366:
                return "至于我跟瑞安……其实我心里还抱着一丝希望。"
            if line == 204371:
                return "我俩明明都爱上对方了……以后会怎么样，谁说得准呢？我还是盼着能有个好结果。"
            return "真要是跟瑞安和好了，只要不让他发现，应该就没什么问题。"
        if line == 204450 and state.sugarcuck:
            return "以前，唯一得瞒着埃里克的就是我跟他爸那层关系。"
        if line == 206872 and not state.thugreform:
            return "伊娃一直怀疑，是不是昔日的好友跟警方做了什么交易，害她进了监狱。可她始终没能证实。"
        if line == 210151 and not state.tyronemuse:
            return "总之，这回大获成功。光是我，还有泰隆那张新专辑，就让媒体聊了好一阵子。"
        if line in (225401, 225402) and not state.sugarcuck:
            if line == 225401:
                return "后来，我跟他爸到底是什么关系，埃里克也看得一清二楚了。"
            return "他连我跟别的男人上床都接受了，怎么也想不明白，我为什么还要甩了他。"
        if line == 225437 and state.breakupv30:
            return "瑞安后来知道我选了另一个男人，很难接受。"
        if line == 227737 and state.breaksugarericcuck:
            return "他得天天想着，亚瑟可以尽情享用我，拿我当他的婊子操。他呢？也就偶尔来看他爸的时候，才有机会见我一面。"
        return what

    config.say_menu_text_filter = wording

    # Use the original in-memory statements, not a second copy of script.rpy.
    # This also leaves translated history available when loading an English save.
    for stmt in script.namemap.itervalues():
        if not isinstance(stmt, (renpy.ast.Say, renpy.ast.Menu, renpy.ast.If)):
            continue
        filename = os.path.splitext(os.path.basename(stmt.filename))[0]
        if isinstance(stmt, renpy.ast.If):
            if filename == "script" and stmt.linenumber in conditions:
                wrong, correct = conditions[stmt.linenumber]
                for i, (expr, block) in enumerate(stmt.entries):
                    if expr == wrong:
                        stmt.entries[i] = (correct, block)
            continue
        if filename not in story:
            continue
        translated = story[filename].get(str(stmt.linenumber))
        if translated is None:
            continue
        if isinstance(stmt, renpy.ast.Say):
            translations.setdefault(stmt.what, translations.get(translated, translated))
            stmt.what = translated
            if filename == "script" and stmt.linenumber in (
                    21189, 26225, 27256, 27257, 27417, 28144, 28145, 28146,
                    36985, 37147, 37149, 38456, 38457, 39247, 40007,
                    42146, 50684, 56118, 56357, 56492, 65588, 65601,
                    71842, 71844, 71847, 71854, 72455, 83298, 86521, 86644, 88031, 88038,
                    92712, 92756, 97889, 98140, 102551, 104373, 104374,
                    107105, 107106, 107362, 108752, 108753, 108754, 110795, 113349, 113785, 113787,
                    114309, 114310, 114311, 114313, 114314, 118913, 118916, 123090, 124150,
                    126237, 126668, 126669, 127574, 127904, 128084, 129053, 130408,
                    131307, 131309, 131698, 131700, 132069, 132071,
                    133764, 133882, 133930, 133982, 137937, 137977, 138625,
                    139673, 141362, 141363, 141793, 141795, 141796, 141799,
                    144709, 144712, 147742, 147743, 147814, 147920, 147921, 147999,
                    148107, 148108, 150089, 161646, 161657, 164243, 164334,
                    165733, 166286, 166657, 171122, 172420, 172475, 172583,
                    173380, 173381, 173398, 173399, 177026, 183555, 183558, 183562,
                    183573, 183580, 183583, 183587, 184991,
                    191056, 191057, 191058, 191059, 192690, 193275, 193279, 194152,
                    194785, 194793, 194804, 194889, 195378, 196113, 196435, 196751,
                    196941, 197218, 197898, 197936, 198564, 198651, 198694, 198695,
                    198697, 198699,
                    202766, 202797, 204318, 204319, 204357, 204360, 204361, 204366,
                    204371, 204376, 204450, 206872, 210151, 222158, 225401, 225402,
                    225437, 227737):
                routes[stmt.name] = (stmt.linenumber, translated)
            elif filename == "dlc" and stmt.linenumber == 1303:
                routes[stmt.name] = ("dlc:1303", translated)
            if stmt.linenumber in corrections[filename]:
                stmt.who = corrections[filename][stmt.linenumber]
                stmt.who_fast = stmt.who is not None
            elif filename == "script" and stmt.linenumber in guest_speakers:
                stmt.who = guest_speakers[stmt.linenumber]
                stmt.who_fast = False
        else:
            for i, caption in enumerate(translated):
                if caption is not None:
                    old_caption, condition, block = stmt.items[i]
                    stmt.items[i] = (caption, condition, block)
