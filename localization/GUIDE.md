# 《乖乖女学坏记》（Good Girl Gone Bad）简中译本

当前底本是 12 版 scripts.rpa 里的 script.rpy（正文、各分支和结局）及 dlc.rpy（穿插于第 22、26、28、30 段及后日谈）。source/ 存原文，按原始行号索引。只翻译游戏提供的文本；全程由模型直接译写，不能调用翻译服务、外部模型或字典拼接代替翻译。分工按原文第一次出现的位置，重复原文可在特定位置单独改译。剧本主要用第一人称回叙，约二十岁、大学在读的阿什莉是叙述者；分支切换时以当前条件、当前说话者和这一次亲疏程度为准。

## 人物、相处方式和译名

* a Ashley Graham 阿什莉·格雷厄姆；Ash 阿什；Foxxy 小狐狸（网名、账号需要保留拼写时用 Foxxy）。不怯场的乖乖女，习惯往好处想。起初会替别人说话、怕扫兴、急着辩解，动摇时先注意到小事，再给自己找个过得去的理由。别用全知口吻提前判她变了。好感、善恶值、性经验、穿着、成瘾和是否恋爱各是各的事。守住界限时可以坚定，放纵线才逐渐理直气壮，黑帮线更干脆；不要通篇套同一种骚话。
* e Eric 埃里克，高中好友、大学交往两年的男友，懂书、偶尔笨拙，关心和自尊都是真的。妹妹 ir Iris 艾瑞丝，自信嘴快，爱看真人秀。父亲 ed Eric's dad 埃里克的爸爸，Arthur Thompson 亚瑟·汤普森。汤普森先生→亚瑟是明确选择，不要擅改成叔叔。绝不能和女主的父亲混淆。
* v Eva 伊娃，从小要好的闺蜜、大学同班，起初有默契，玩笑不见外。之后可能亲密、分道扬镳、互相怂恿或暗中较劲。d Dave 戴夫，开场是伊娃的男友，学美术、会观察，安静但不木讷；谈画和谈感情的分寸随两人关系变。
* j Jessica 杰西卡，Jess 杰丝；同学，玩得开，常把挑衅说得像玩笑，低谷时别硬撑成潇洒。k Jack 杰克，健身房老板，靠自信和戏谑掌控谈话，princess 小公主。t Tyrone West 泰隆·韦斯特，说唱歌手，自负，讲排场、节奏直给，不造中文方言。n Natasha 娜塔莎，Nat 娜特。js Jasmin 贾丝敏，按摩师，女性，用“她”；开场爱撩，会拿“小狐狸”逗阿什莉，DLC 注意轻佻和认真时的落差。别把人物偏见改成中立科普。
* ad Dad 爸爸／爸，Bernard 伯纳德；am Mom 妈妈／妈，Monica 莫妮卡；eth Ethan 伊森。亲属称呼看谁在说话。Daddy 在亲昵、调情或支配语境用“爸爸”，sugar daddy 金主／金主爸爸，不能混成同一个人。
* w Wilson 威尔逊；g Edgar 埃德加；en Enrico 恩里科；tg Thug 混混；sh Sheldon 谢尔顿；dog Doug 道格；dam Damian 达米安；ry Ryan 瑞安；jo Jolene 乔琳；rosa Rosa 罗莎；no Norman 诺曼；mk Mark 马克；jb Jacob 雅各布；dan/danny Danny 丹尼；kv Kevin 凯文；bubba Bubba 布巴；tdog T-Dog T狗；frank Franklin 富兰克林；ceo Dan Hartman 丹·哈特曼／哈特曼先生；hu Hugo 雨果；linda Linda 琳达；anna Anna 安娜；Leon 里昂；Rodrigo 罗德里戈；Penelope 佩内洛普；Fertittas 费尔蒂塔家族。
* bou 保安／门卫，pol 警察，staff 工作人员，doctor 医生，news 记者，girl 女孩，guy 男人，whale 肥婆，anon 播报员，sale 销售员，cht 聊天室，bbc 黑人，baller 巴勒帮成员，mate 狱友，unknown ？？？。群聊、采访、内心独白要分得开。

## 固定用语

Alpha Fitness 阿尔法健身房；Vixxxen 魅狐夜店；The Wheel 轮盘会所；The Blank Page 白纸书店；Hot Girls Board 辣妹榜；Instagram 可用 Instagram／Ins；Somalia 索马里。The Kings 国王帮，Vatos Locos 疯子帮，Vatos 疯子帮，Looper Street Ballers 卢珀街巴勒帮（简称巴勒帮）。

Foxxy Doll 固定译“狐狸娃娃”，与日常昵称“小狐狸”区分。open relationship 开放式关系；身体细节统一写“文身”“乳钉”“脐钉”“阴蒂环”“G 点”。三款玩具依次为 Average Joe“普通乔”、Bad Boy“坏小子”、Mandingo King“曼丁哥之王”。

状态栏的 good、bad、money、fame 依次为“乖巧”“叛逆”“金钱”“名气”。数值增减用“金钱 +1”“名气 −1”，置零用“归零”。选项是玩家当下说的话或做的事，不擅加结果标签、数值攻略、道德评价。

## 文风与边界

当代欧美城市，朋友会抢话、打岔、说半句；旁白是她自己在想，不是译者在给剧情写说明。能说“我哪知道”就别说“我怎么会知道这一点呢”。保留笑点、刻薄和欲言又止；ha ha、well、you know 不必机械照搬，但不要漏整行或删掉犹豫。成年人的粗话和性描写不要冲淡，根据原文情绪可适度加重下流、放荡、羞辱或自嘲的语气，选用自然的脏话和口语，拒绝日式套话、文绉绉的器官比喻、机械地每句都塞“操”。不新编动作、对象、经历或动机；区分拒绝、屈从、犹豫、调情和主动索取。原作里的攻击性由人物承担，不给叙述者擅添立场。留意条件中 bf/gf、single、cheat、pursue、good/bad、thug、whore、bimbo、addicted 等信号。

中文全角标点，停顿“……”，打断“——”，引语“”和‘’，不在每句台词外加引号。无主短句尽量读得出说话人。保持每一条原文对应一条中文，分句可调，跨条不可吞并。颜色、图标、超链接、数字、变量、网址按工具说明保留。操作键和网址不译，专名不随手音译成多个版本。

补充：Super Gossip／Gossip 杂志均用《超级八卦》；Mystic Mac’s gin “神秘麦克”金酒；McGregor 麦格雷戈。
威尔逊的 mamacita“小美妞”。泰隆的单曲 Snow Bunnies《小白兔》，副歌“我就爱那小白兔，我就爱那小白兔。”；Baka Harambe 巴卡·哈兰贝。
Nasty Cams 骚猫直播（首次在邮件中介绍可带英文名）。人物、网址、歌词均以原作已有内容为准。
