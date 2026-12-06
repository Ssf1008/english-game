# -*- coding: utf-8 -*-
"""根据单词表照片整理词库。中文取短释义，方便孩子看。"""
import json
from pathlib import Path

books = []
cur_b = cur_u = None

def book(i, name, advise=""):
    global cur_b, cur_u
    cur_b = {"id": i, "name": name, "advise": advise, "units": []}
    books.append(cur_b)
    cur_u = None

def unit(i, name):
    global cur_u
    cur_u = {"id": i, "name": name, "words": []}
    cur_b["units"].append(cur_u)

def add(pairs):
    seen = set()
    for en, zh in pairs:
        key = en.strip().lower()
        if not key or key in seen:
            continue
        seen.add(key)
        cur_u["words"].append({"en": en.strip(), "zh": zh.strip()})

book("3a", "三年级上册", "建议从这里开始")
unit("welcome", "Welcome · 打招呼")
add([
    ("hello", "你好"), ("hi", "嗨，你好"), ("I", "我"), ("my", "我的"),
    ("your", "你的"), ("name", "名字"), ("goodbye", "再见"),
    ("school", "学校"), ("book", "书"), ("good", "好的"),
    ("morning", "早上"), ("good morning", "早上好"),
    ("Ms", "女士"), ("nice", "令人开心的"), ("day", "一天"),
    ("have", "有"), ("a", "一个"), ("what", "什么"), ("be", "是"),
    ("welcome", "欢迎"), ("stand", "站"), ("sit", "坐"),
    ("stand up", "起立"), ("sit down", "坐下"),
    ("open", "打开"), ("close", "合上"), ("point", "指"),
    ("say", "说"), ("read", "读"), ("listen", "听"), ("write", "写"),
])
unit("u1", "Unit 1 · 你和我")
add([
    ("you", "你"), ("me", "我"), ("we", "我们"), ("they", "他们"),
    ("he", "他"), ("she", "她"), ("our", "我们的"),
    ("friend", "朋友"), ("meet", "认识"), ("play", "玩"),
    ("happy", "高兴的"), ("new", "新的"), ("nine", "九"),
    ("too", "也"), ("from", "从"), ("the", "这个"),
    ("come", "来"), ("and", "和"), ("with", "和……一起"),
    ("no", "不"), ("help", "帮助"), ("here", "在这里"),
    ("here you are", "给你"), ("thank", "谢谢"), ("together", "一起"),
    ("OK", "好的"), ("great", "很棒"), ("song", "歌曲"),
    ("sing", "唱"), ("now", "现在"), ("know", "知道"),
    ("everybody", "每个人"), ("everyone", "每个人"),
    ("twin", "双胞胎"), ("age", "年龄"), ("dear", "亲爱的"),
    ("do", "做"), ("let's", "让我们"),
])
unit("u2", "Unit 2 · 身边的东西")
add([
    ("pen", "钢笔"), ("pencil", "铅笔"), ("pencil case", "铅笔盒"),
    ("bag", "包"), ("schoolbag", "书包"), ("ruler", "尺子"),
    ("eraser", "橡皮"), ("thing", "东西"), ("this", "这，这个"),
    ("that", "那，那个"), ("it", "它"), ("yes", "是的"), ("not", "不"),
    ("in", "在……里"), ("look", "看"), ("find", "找到"),
    ("guess", "猜"), ("please", "请"), ("there", "在那里"),
    ("bye", "再见"), ("kid", "小孩"), ("back", "回到"),
    ("come back", "回来"), ("pack", "收拾好"), ("for", "为了"),
    ("lost and found", "失物招领"),
])
unit("u3", "Unit 3 · 颜色")
add([
    ("red", "红色"), ("yellow", "黄色"), ("blue", "蓝色"),
    ("green", "绿色"), ("black", "黑色"), ("pink", "粉色"),
    ("orange", "橙色"), ("purple", "紫色"), ("colour", "颜色"),
    ("colourful", "色彩丰富的"), ("rainbow", "彩虹"),
    ("balloon", "气球"), ("umbrella", "伞"), ("picture", "图画"),
    ("want", "想要"), ("see", "看见"), ("can", "能，会"),
    ("many", "许多"), ("today", "今天"), ("fun", "有趣的"),
    ("right", "对的"), ("first", "第一"), ("clothes", "衣服"),
    ("world", "世界"), ("paint", "画画"), ("magical", "神奇的"),
    ("so", "这么"),
])
unit("u4", "Unit 4 · 数字和小动物")
add([
    ("one", "一"), ("two", "二"), ("three", "三"), ("four", "四"),
    ("five", "五"), ("six", "六"), ("seven", "七"), ("eight", "八"),
    ("ten", "十"), ("eleven", "十一"), ("twelve", "十二"),
    ("number", "数字"), ("count", "数数"), ("bird", "鸟"),
    ("who", "谁"), ("how", "怎样"), ("egg", "蛋"), ("baby", "婴儿"),
    ("sheep", "绵羊"), ("hungry", "饿了"), ("big", "大的"),
    ("little", "小的"), ("beautiful", "美丽的"), ("make", "制作"),
    ("show", "给……看"), ("rope", "绳子"), ("only", "只，仅仅"),
    ("around", "在……周围"), ("us", "我们"), ("all", "全部"),
    ("everywhere", "各个地方"),
])
unit("u5", "Unit 5 · 家人")
add([
    ("family", "家庭"), ("dad", "爸爸"), ("mum", "妈妈"),
    ("daddy", "爸爸"), ("mummy", "妈妈"),
    ("brother", "哥哥，弟弟"), ("sister", "姐姐，妹妹"),
    ("grandpa", "爷爷，外公"), ("grandma", "奶奶，外婆"),
    ("dog", "狗"), ("photo", "照片"), ("love", "爱"),
    ("where", "在哪里"), ("people", "人们"), ("story", "故事"),
    ("cap", "帽子"), ("box", "盒子"), ("come on", "加油"),
    ("but", "但是"), ("worry", "担心"), ("on", "在……上面"),
])
unit("u6", "Unit 6 · 家")
add([
    ("home", "家"), ("sweet", "甜蜜的"), ("room", "房间"),
    ("bedroom", "卧室"), ("bathroom", "浴室"), ("kitchen", "厨房"),
    ("dining room", "餐厅"), ("living room", "客厅"),
    ("door", "门"), ("chair", "椅子"), ("bed", "床"),
    ("toy", "玩具"), ("table", "桌子"), ("cat", "猫"),
    ("ball", "球"), ("apple", "苹果"), ("like", "喜欢"),
    ("run", "跑"), ("put", "放"), ("under", "在……下面"),
    ("sun", "太阳"), ("share", "分享"), ("game", "游戏"),
    ("lucky", "幸运的"), ("their", "他们的"), ("think", "想"),
    ("cooking", "做饭"),
])

book("3b", "三年级下册")
unit("u1", "Unit 1 · 动物")
add([
    ("animal", "动物"), ("panda", "大熊猫"), ("elephant", "大象"),
    ("bear", "熊"), ("giraffe", "长颈鹿"), ("monkey", "猴子"),
    ("tiger", "老虎"), ("lion", "狮子"), ("zebra", "斑马"),
    ("zoo", "动物园"), ("cute", "可爱的"), ("strong", "强壮的"),
    ("tall", "高的"), ("short", "矮的"), ("small", "小的"),
    ("fast", "快的"), ("white", "白色的"), ("brown", "棕色的"),
    ("draw", "画画"), ("go", "走，去"), ("out", "向外"),
    ("them", "他们"), ("him", "他"), ("move", "移动"),
    ("road", "路"), ("dance", "跳舞"), ("hat", "帽子"), ("shoe", "鞋"),
])
unit("u2", "Unit 2 · 身体")
add([
    ("body", "身体"), ("head", "头"), ("eye", "眼睛"), ("ear", "耳朵"),
    ("mouth", "嘴"), ("nose", "鼻子"), ("hand", "手"), ("arm", "手臂"),
    ("leg", "腿"), ("foot", "脚"), ("toe", "脚趾"), ("hair", "头发"),
    ("face", "脸"), ("touch", "摸"), ("child", "儿童"),
    ("hear", "听见"), ("smell", "闻"), ("talk", "说话"),
    ("eat", "吃"), ("stop", "停止"), ("snowman", "雪人"),
    ("long", "长的"), ("cool", "酷的"), ("best", "最好的"),
    ("ask", "问"), ("answer", "回答"), ("different", "不同的"),
])
unit("u3", "Unit 3 · 食物")
add([
    ("food", "食物"), ("yummy", "好吃的"), ("rice", "米饭"),
    ("noodles", "面条"), ("meat", "肉"), ("fish", "鱼"),
    ("chicken", "鸡肉"), ("fruit", "水果"), ("banana", "香蕉"),
    ("grape", "葡萄"), ("strawberry", "草莓"), ("tomato", "西红柿"),
    ("carrot", "胡萝卜"), ("vegetable", "蔬菜"), ("milk", "牛奶"),
    ("juice", "果汁"), ("breakfast", "早餐"), ("lunch", "午餐"),
    ("bread", "面包"), ("cake", "蛋糕"), ("egg", "蛋"),
    ("apple", "苹果"), ("tea", "茶"), ("water", "水"),
    ("hot", "热的"), ("hungry", "饿了"),
    ("salad", "沙拉"), ("bean", "豆子"), ("cucumber", "黄瓜"),
    ("corn", "玉米"), ("beef", "牛肉"), ("dumpling", "水饺"),
    ("sandwich", "三明治"), ("sushi", "寿司"),
])
unit("u4", "Unit 4 · 爱好和食物")
add([
    ("hobby", "爱好"), ("swim", "游泳"), ("free", "空闲的"),
    ("after", "在……之后"), ("lot", "许多"), ("a lot", "许多"),
    ("these", "这些"), ("his", "他的"), ("man", "男人"),
    ("learn", "学习"), ("plant", "植物"), ("question", "问题"),
    ("watch", "看，观察"), ("study", "学习"), ("interesting", "有趣的"),
    ("grow", "生长"), ("robot", "机器人"), ("kite", "风筝"),
    ("garden", "花园"), ("afternoon", "下午"), ("week", "星期"),
    ("tree", "树"), ("sandwich", "三明治"), ("cake", "蛋糕"),
    ("hot dog", "热狗"), ("ice cream", "冰淇淋"),
])
unit("u5", "Unit 5 · 时间")
add([
    ("clock", "时钟"), ("o'clock", "……点钟"), ("time", "时间"),
    ("fifteen", "十五"), ("thirty", "三十"), ("forty-five", "四十五"),
    ("half", "一半"), ("dinner", "晚餐"), ("tell", "告诉"),
    ("afternoon", "下午"), ("evening", "晚上"), ("past", "过了"),
    ("Monday", "星期一"), ("Tuesday", "星期二"), ("Wednesday", "星期三"),
    ("Thursday", "星期四"), ("Friday", "星期五"),
    ("Saturday", "星期六"), ("Sunday", "星期日"),
])
unit("u6", "Unit 6 · 学校")
add([
    ("class", "课，班级"), ("lesson", "课"), ("English", "英语"),
    ("maths", "数学"), ("science", "科学"), ("art", "美术"),
    ("subject", "学科"), ("homework", "作业"), ("need", "需要"),
    ("her", "她的"), ("busy", "忙的"), ("old", "年老的"),
    ("card", "卡片"), ("flower", "花"), ("music", "音乐"),
    ("piano", "钢琴"), ("basketball", "篮球"), ("football", "足球"),
    ("computer", "电脑"), ("park", "公园"), ("visit", "看望"),
    ("teacher", "老师"), ("idea", "主意"), ("teach", "教"),
])

book("4a", "四年级上册")
unit("u1", "Unit 1 · 运动")
add([
    ("sport", "体育运动"), ("jump", "跳"), ("high", "高高地"),
    ("far", "远"), ("ping-pong", "乒乓球"), ("volleyball", "排球"),
    ("across", "穿过"), ("hope", "希望"), ("lose", "失去"),
    ("because", "因为"), ("other", "别的"), ("money", "钱"),
    ("hard", "困难的"), ("kind", "友好的"), ("keep", "持续"),
    ("month", "一个月"), ("ill", "生病的"), ("year", "年"),
    ("remember", "记住"), ("fail", "失败"), ("give", "给"),
    ("give up", "放弃"), ("never", "从不"), ("try", "尝试"),
    ("try your best", "尽最大努力"), ("star", "明星"),
    ("player", "运动员"), ("ability", "能力"),
])
unit("u2", "Unit 2 · 家务")
add([
    ("wash", "洗"), ("dish", "盘子"), ("feed", "喂"),
    ("sweep", "扫地"), ("floor", "地板"), ("rubbish", "垃圾"),
    ("chore", "家务"), ("tidy", "整齐的"), ("easy", "容易的"),
    ("clean", "把……弄干净"), ("dirty", "脏的"), ("desk", "书桌"),
    ("again", "又，再一次"), ("also", "还"), ("feel", "觉得"),
    ("tired", "累的"), ("helpful", "爱帮忙的"), ("house", "房子"),
    ("water", "给……浇水"), ("yard", "庭院"), ("pig", "猪"),
    ("cow", "奶牛"), ("grass", "草"), ("warm", "温暖的"),
])
unit("u3", "Unit 3 · 天气")
add([
    ("weather", "天气"), ("sunny", "晴朗的"), ("cloud", "云"),
    ("cloudy", "多云的"), ("wind", "风"), ("windy", "有风的"),
    ("rain", "雨"), ("rainy", "下雨的"), ("snow", "雪"),
    ("cold", "冷的"), ("hot", "热的"), ("any", "任何一个"),
    ("or", "或者"), ("enjoy", "享受"), ("diary", "日记"),
    ("teacher", "老师"), ("coat", "外套"), ("December", "十二月"),
    ("later", "之后"), ("real", "真的"), ("turn", "转动"),
    ("turn on", "打开"), ("TV", "电视"),
])
unit("u4", "Unit 4 · 季节")
add([
    ("wonderful", "令人惊喜的"), ("season", "季节"),
    ("spring", "春天"), ("summer", "夏天"), ("autumn", "秋天"),
    ("winter", "冬天"), ("favourite", "最喜欢的"),
    ("birthday", "生日"), ("fly", "放飞"), ("happen", "发生"),
    ("snowstorm", "暴风雪"), ("wait", "等"), ("beach", "海滩"),
    ("sea", "海"), ("quite", "非常"), ("join", "加入"),
    ("ice cream", "冰淇淋"), ("round", "循环的"),
])
unit("u5", "Unit 5 · 交通")
add([
    ("bus", "公共汽车"), ("car", "汽车"), ("train", "火车"),
    ("city", "城市"), ("town", "城镇"), ("ship", "大船"),
    ("plane", "飞机"), ("bike", "自行车"), ("truck", "卡车"),
    ("subway", "地铁"), ("travel", "旅行"), ("near", "近的"),
    ("place", "地方"), ("way", "路"), ("picnic", "野餐"),
    ("live", "住"), ("wear", "穿"), ("minute", "分钟"),
    ("sky", "天空"), ("away", "离开"),
])
unit("u6", "Unit 6 · 问路")
add([
    ("library", "图书馆"), ("cinema", "电影院"),
    ("hospital", "医院"), ("supermarket", "超市"),
    ("museum", "博物馆"), ("centre", "中心"),
    ("left", "左边"), ("straight", "笔直地"), ("wheel", "车轮"),
    ("tomorrow", "明天"), ("woman", "女士"), ("wish", "愿望"),
    ("walk", "走路"), ("cross", "横穿"), ("careful", "小心的"),
    ("be careful", "当心"), ("girl", "女孩"), ("aunt", "姑母，姨母"),
    ("step", "步"), ("own", "自己的"),
])

book("4b", "四年级下册")
unit("u1", "Unit 1 · 职业")
add([
    ("doctor", "医生"), ("nurse", "护士"), ("farmer", "农民"),
    ("cook", "厨师"), ("driver", "司机"), ("writer", "作家"),
    ("worker", "工人"), ("painter", "画家"), ("scientist", "科学家"),
    ("police", "警察"), ("police officer", "警官"),
    ("fireman", "消防员"), ("postman", "邮递员"),
    ("father", "爸爸"), ("aunt", "姑母，姨母"), ("uncle", "叔叔，伯伯"),
    ("fire", "火"), ("fire station", "消防站"),
    ("police station", "警察局"), ("restaurant", "餐馆"),
    ("station", "站"), ("safe", "安全的"), ("letter", "信"),
    ("mountain", "高山"), ("night", "夜晚"), ("bring", "带来"),
])
unit("u2", "Unit 2 · 感觉")
add([
    ("laugh", "笑"), ("sad", "伤心的"), ("cry", "哭"),
    ("angry", "生气的"), ("scared", "害怕的"), ("excited", "兴奋的"),
    ("surprised", "吃惊的"), ("worried", "担心的"), ("feeling", "感觉"),
    ("better", "好一些"), ("cough", "咳嗽"), ("ill", "生病的"),
    ("shout", "大声说"), ("shake", "发抖"), ("huge", "巨大的"),
    ("gift", "礼物"), ("should", "应该"), ("break", "打破"),
    ("street", "大街"), ("next", "下一个"), ("practise", "练习"),
])
unit("u3", "Unit 3 · 才艺")
add([
    ("talent", "才能"), ("act", "表演"), ("magic", "魔术"),
    ("shine", "表现突出"), ("puzzle", "拼图"), ("dancer", "舞蹈演员"),
    ("win", "赢"), ("duck", "鸭"), ("boy", "男孩"),
    ("slowly", "缓慢地"), ("anything", "任何事情"), ("enough", "足够"),
    ("just", "只是"),
])
unit("u4", "Unit 4 · 植物")
add([
    ("life", "生活"), ("seed", "种子"), ("earth", "泥土"),
    ("root", "根"), ("stem", "茎"), ("leaf", "叶子"),
    ("thin", "细的"), ("dig", "挖"), ("sunflower", "向日葵"),
    ("wheat", "小麦"), ("cotton", "棉花"), ("sleep", "睡觉"),
    ("mouse", "老鼠"), ("cabbage", "卷心菜"), ("paper", "纸"),
    ("forest", "森林"), ("nature", "大自然"), ("lovely", "可爱的"),
    ("student", "学生"), ("grow", "生长"), ("flower", "花"),
    ("tree", "树"), ("grass", "草"),
])
unit("u5", "Unit 5 · 活动")
add([
    ("event", "活动"), ("drama", "戏剧"), ("trip", "旅行"),
    ("fair", "集市"), ("festival", "节日"), ("party", "聚会"),
    ("Christmas", "圣诞节"), ("present", "礼物"),
    ("raindrop", "雨滴"), ("horn", "角"),
])
unit("u6", "Unit 6 · 衣服")
add([
    ("shirt", "衬衫"), ("T-shirt", "T恤"), ("skirt", "半身裙"),
    ("shorts", "短裤"), ("trousers", "裤子"), ("dress", "连衣裙"),
    ("sweater", "毛衣"), ("scarf", "围巾"), ("coat", "外套"),
    ("robe", "长袍"), ("uniform", "制服"), ("same", "相同的"),
    ("the same", "一样"), ("wrong", "错的"), ("clever", "聪明的"),
    ("whale", "鲸"), ("Mr", "先生"),
])

book("5a", "五年级上册")
unit("u1", "Unit 1 · 食物")
add([
    ("plate", "盘子"), ("food group", "食物类别"), ("candy", "糖果"),
    ("chocolate", "巧克力"), ("cola", "可乐"), ("chips", "炸薯条"),
    ("soup", "汤"), ("potato", "土豆"), ("bread", "面包"),
    ("biscuit", "饼干"), ("sugar", "糖"), ("oil", "油"),
    ("snack", "小吃"), ("bottle", "瓶子"), ("nut", "坚果"),
    ("choose", "选择"), ("healthy", "健康的"), ("bad", "不好的"),
    ("heavy", "重的"), ("sleepy", "困倦的"), ("always", "总是"),
    ("problem", "问题"), ("slow", "慢的"), ("enough", "足够"),
    ("that's enough", "够了"), ("a few", "一些"), ("oats", "燕麦"),
])
unit("u2", "Unit 2 · 节约")
add([
    ("waste", "废料"), ("plastic", "塑料"), ("throw", "扔"),
    ("useful", "有用的"), ("recycle", "回收利用"), ("each", "每个"),
    ("metal", "金属"), ("newspaper", "报纸"), ("into", "进入"),
    ("turn into", "变成"), ("beginning", "开始"), ("shop", "商店"),
    ("seat", "座位"), ("land", "陆地"), ("over", "超过"),
    ("flat", "平的"), ("off", "离开"), ("take off", "拿掉"),
])
unit("u3", "Unit 3 · 朋友")
add([
    ("friendship", "友谊"), ("unhappy", "不开心的"), ("both", "两个都"),
    ("funny", "有趣的"), ("musical", "擅长音乐的"), ("rabbit", "兔子"),
    ("key", "关键"), ("parent", "父母"), ("similar", "相似的"),
    ("plan", "计划"), ("openly", "坦诚地"), ("tip", "建议"),
    ("buy", "买"), ("medicine", "药"), ("hurry", "赶紧"),
    ("classroom", "教室"), ("afraid", "害怕的"), ("metre", "米"),
])
unit("u4", "Unit 4 · 目标和健康")
add([
    ("goal", "目标"), ("drink", "喝"), ("healthily", "健康地"),
    ("exercise", "锻炼"), ("survey", "调查"), ("top", "最高的"),
    ("test", "测试"), ("October", "十月"), ("November", "十一月"),
    ("complete", "完成"), ("sentence", "句子"), ("match", "比赛"),
    ("late", "迟到的"), ("be late", "迟到"), ("before", "在……以前"),
    ("sell", "卖"), ("healthy", "健康的"),
])
unit("u5", "Unit 5 · 将来")
add([
    ("future", "将来"), ("moon", "月亮"), ("drive", "开车"),
    ("pet", "宠物"), ("space", "太空"), ("danger", "危险"),
    ("glass", "玻璃"), ("celebrate", "庆祝"), ("hundred", "一百"),
    ("pie", "派"), ("fries", "炸薯条"), ("bright", "明亮的"),
    ("shape", "形状"), ("pill", "药片"),
])
unit("u6", "Unit 6 · 节日")
add([
    ("boat", "小船"), ("mooncake", "月饼"), ("September", "九月"),
    ("zookeeper", "动物园饲养员"), ("candle", "蜡烛"),
    ("merry", "快乐的"), ("Merry Christmas", "圣诞快乐"),
    ("celebration", "庆祝活动"), ("bell", "铃"), ("celebrate", "庆祝"),
])

book("5b", "五年级下册")
unit("u1", "Unit 1 · 假期")
add([
    ("holiday", "假期"), ("pay", "付款"), ("ride", "骑"),
    ("could", "可以"), ("skier", "滑雪者"), ("camp", "营地"),
    ("summer camp", "夏令营"), ("training", "训练"),
    ("third", "第三"), ("mean", "意思是"), ("film", "电影"),
    ("difficulty", "困难"), ("guitar", "吉他"), ("full", "吃饱了"),
    ("become", "成为"), ("second", "第二"), ("most", "最多"),
    ("hero", "英雄"), ("heart", "心"), ("volunteer", "志愿者"),
    ("lunchtime", "午餐时间"),
])
unit("u2", "Unit 2 · 玩乐")
add([
    ("winner", "获胜者"), ("hill", "小山"), ("June", "六月"),
    ("yesterday", "昨天"), ("playground", "操场"), ("poem", "诗"),
    ("playful", "爱玩的"), ("side", "旁边"), ("someone", "某人"),
    ("ukulele", "尤克里里"), ("care", "照顾"), ("home", "家"),
])
unit("u3", "Unit 3 · 故事")
add([
    ("adventure", "冒险"), ("history", "历史"), ("mystery", "悬疑故事"),
    ("fantasy", "幻想故事"), ("science fiction", "科幻小说"),
    ("journey", "旅行"), ("west", "西边"), ("thousand", "一千"),
    ("nation", "民族"), ("horse", "马"), ("horseback", "马背"),
    ("librarian", "图书馆管理员"), ("secret", "秘密的"),
    ("title", "标题"), ("cousin", "堂表兄弟姐妹"),
    ("friendly", "友好的"), ("nature", "大自然"), ("would", "愿意"),
])
unit("u4", "Unit 4 · 物品和家人")
add([
    ("lamp", "灯"), ("pot", "陶罐"), ("pillow", "枕头"),
    ("mirror", "镜子"), ("icebox", "冰箱"), ("ancient", "古代的"),
    ("ago", "以前"), ("central", "中部的"), ("silk", "丝绸"),
    ("really", "真的"), ("February", "二月"), ("March", "三月"),
    ("expensive", "昂贵的"), ("river", "河"), ("quickly", "快速地"),
    ("pull", "拉"), ("hole", "洞"), ("cheese", "奶酪"),
    ("daughter", "女儿"), ("choice", "选择"), ("save", "救"),
    ("protect", "保护"), ("voice", "声音"), ("painting", "绘画"),
    ("building", "建筑物"), ("pair", "一对"), ("cave", "洞穴"),
    ("solve", "解决"), ("air", "空气"), ("British", "英国的"),
])
unit("u5", "Unit 5 · 探案")
add([
    ("coin", "硬币"), ("strange", "奇怪的"), ("carefully", "小心地"),
    ("its", "它的"), ("detective", "侦探"), ("prison", "监狱"),
    ("steal", "偷"), ("jewel", "珠宝"), ("shiny", "发光的"),
    ("message", "消息"), ("another", "另一个"), ("north", "向北"),
])
unit("u6", "Unit 6 · 速度和城市")
add([
    ("high-speed", "高速的"), ("surprise", "意想不到的事"),
    ("hamburger", "汉堡包"), ("share", "共享"), ("teahouse", "茶馆"),
    ("break", "折断"), ("million", "百万"), ("climb", "攀登"),
    ("ladder", "梯子"), ("steel", "钢"),
])

book("6a", "六年级上册")
unit("u1", "Unit 1 · 购物")
add([
    ("save", "储蓄"), ("spend", "花钱"), ("pocket money", "零花钱"),
    ("shopkeeper", "店主"), ("golden touch", "点石成金"),
    ("gold", "黄金"), ("everything", "每件事物"), ("smile", "微笑"),
    ("clang", "叮当声"), ("saving", "存钱"), ("crayon", "彩色蜡笔"),
    ("surprised", "吃惊的"),
])
unit("u2", "Unit 2 · 看法和故事")
add([
    ("opinion", "看法"), ("fact", "事实"), ("peel", "外皮"),
    ("health", "健康"), ("than", "比"), ("grey", "灰色"),
    ("dinosaur", "恐龙"), ("line", "线"), ("debate", "讨论"),
    ("fairy tale", "童话"), ("explore", "探索"), ("truth", "事实"),
    ("reason", "原因"),
])
unit("u3", "Unit 3 · 自然")
add([
    ("desert", "沙漠"), ("grassland", "草原"), ("lake", "湖"),
    ("natural", "天然的"), ("wonder", "奇观"),
    ("square kilometre", "平方千米"), ("deep", "深的"),
    ("plateau", "高原"), ("waterfall", "瀑布"), ("wide", "宽的"),
    ("famous", "著名的"), ("traveller", "旅行者"),
    ("interested", "感兴趣的"), ("young", "年轻的"),
    ("bottom", "底部"), ("fine", "好的"), ("window", "窗户"),
    ("bird feeder", "鸟食罐"), ("cloth", "布料"), ("string", "细绳"),
    ("glue", "胶水"), ("fold", "折叠"), ("fan", "扇子"),
    ("instrument", "乐器"), ("material", "材料"), ("drum", "鼓"),
])
unit("u4", "Unit 4 · 发明")
add([
    ("invention", "发明"), ("wheelchair", "轮椅"), ("phone", "电话"),
    ("tooth", "牙齿"), ("easily", "容易地"), ("inventor", "发明家"),
    ("middle", "中间"),
])
unit("u5", "Unit 5 · 生病")
add([
    ("matter", "要紧"), ("fever", "发烧"), ("runny", "流鼻涕的"),
    ("sore", "疼痛的"), ("throat", "喉咙"), ("headache", "头痛"),
    ("toothache", "牙痛"), ("flu", "流感"), ("virus", "病毒"),
    ("blackboard", "黑板"), ("dark", "昏暗的"), ("gladly", "高兴地"),
])
unit("u6", "Unit 6 · 风景")
add([
    ("view", "视野，风景"), ("bridge", "桥"), ("neck", "脖子"),
    ("luck", "幸运"), ("speak", "说话"), ("April", "四月"),
    ("splash", "溅湿"), ("cultural", "文化的"), ("pretty", "好看的"),
])

path = Path(r"E:\git\english-game\words.js")
path.write_text("window.WORD_BOOKS = " + json.dumps(books, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
n = sum(len(u["words"]) for b in books for u in b["units"])
print(f"books={len(books)} units={sum(len(b['units']) for b in books)} words={n}")
for b in books:
    counts = ", ".join(f"{u['id']}:{len(u['words'])}" for u in b["units"])
    print(b["id"], b["name"], counts)
