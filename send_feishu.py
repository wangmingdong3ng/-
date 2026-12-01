#!/usr/bin/env python3
import os
import sys
import json
import requests
import random
from datetime import datetime, timedelta, timezone

# 工作日文案（周一到周四，80条）
WORKDAY_MESSAGES = [
    # 下班开心类
    "忙碌一天终于落幕，顺利下班，身心终于得到彻底解放。",
    "下班铃声响起，属于自己的自由时光正式如约而至。",
    "结束一整天繁杂工作，满心欢喜奔赴属于自己的小生活。",
    "今日所有工作任务圆满收尾，疲惫暂且到此告一段落。",
    "准时下班打卡完毕，收拾好心情，悠闲自在悄悄溜走啦。",
    "关掉忙碌的电脑屏幕，正式开启属于自己的惬意生活。",
    "愉快下班告别忙碌，坚守生活本心，坚决拒绝无谓加班。",
    "今日所有工作全部清零，卸下一身疲惫，轻松迎接夜晚。",
    "顺利完成下班打卡，收拾随身物品，悠闲自在转身离开。",
    "熬过整日忙碌时光，终于可以卸下疲惫，安心奔赴归家。",
    
    # 吃货类
    "结束一天辛苦忙碌，开始纠结今晚究竟要吃什么美味佳肴。",
    "疲惫夜晚需要美味治愈，火锅烧烤即刻出发，尽情享用。",
    "烦闷日常需要甜意治愈，一杯温热奶茶，抚平所有不开心。",
    "辛苦忙碌一整天，今晚一定要吃上一顿丰盛美食好好犒劳。",
    "不用下厨辛苦做饭，点一份暖心外卖，温柔慰藉疲惫身心。",
    "燥热烦闷时刻来临，开一瓶清爽汽水，瞬间治愈所有不开心。",
    "夜色渐浓烟火升起，属于夜晚的专属美食小店正式营业。",
    "惬意夜晚搭配美味，酥脆炸鸡冰爽啤酒，快乐全部安排上。",
    "肚子早已发出饥饿信号，收拾好心情，即刻开启美味晚餐。",
    "世间美食皆不可辜负，三餐烟火温暖，每一口都值得珍惜。",
    
    # 放松类
    "抛开所有工作琐碎烦恼，正式开启慵懒舒适的躺平模式。",
    "卸下整日工作疲惫，柔软沙发便是此刻专属的温馨小窝。",
    "告别忙碌琐碎日常，开启沉浸式追剧时光，治愈所有疲惫。",
    "指尖轻握手机漫游世间，琐碎烦恼消散，快乐时刻相伴。",
    "沉浸精彩剧集世界之中，忘记所有烦恼，悠然度过漫漫长夜。",
    "慵懒窝在沙发随意舒展，全身心放松，享受此刻舒适惬意。",
    "忙碌过后静下心来舒缓身心，慢慢积蓄能量，治愈日常疲惫。",
    "闲暇时刻刷刷趣味视频，抛开生活压力，舒缓内心所有烦闷。",
    "结束整日紧绷工作状态，专属休闲游戏时光此刻正式开启。",
    "沉溺夜晚悠闲自在时光，逍遥自在，稳居今日熬夜小冠军。",
    
    # 睡觉类
    "下定决心告别熬夜陋习，今晚一定要早早入睡，安稳入眠。",
    "卸下一身疲惫安然入睡，一夜好梦相伴，静待崭新清晨。",
    "夜晚身心安稳松弛，香甜睡眠常伴，从未体会过失眠滋味。",
    "明知熬夜伤身伤神，可夜晚思绪万千，依旧迟迟不愿入眠。",
    "抛开白日所有繁杂琐事，心无杂念，安心入眠进入甜梦。",
    "柔软床铺早已温柔召唤，疲惫尽数消散，奔赴温暖梦乡。",
    "夜晚充足安稳睡眠，补足每日元气，方能迎接白日忙碌。",
    "夜色温柔晚风轻拂，轻声道一声晚安，温柔赠予整个世界。",
    "放下所有烦恼与忧愁，愿一夜温柔好梦，治愈整日疲惫。",
    "奔赴温暖柔软梦乡，梦里万事顺遂，所有美好皆能相遇。",
    
    # 调皮类
    "今日辛苦忙碌暂且落幕，整理好心情，明日依旧继续前行。",
    "循环往复日常已开启，明日依旧奔赴生活，辛苦搬砖度日。",
    "日复一日努力认真工作，所有奔波辛劳，只为日后安心躺平。",
    "奔波劳碌辛苦赚取生活，所有努力所得，只为随心自在花费。",
    "日复一日早起辛苦上班，所有奔波缘由，不过是为准时下班。",
    "工作间隙短暂放松自在，享受片刻悠闲，快乐时刻不停歇。",
    "平淡寻常一日悄然度过，慢悠悠度过日常，自在混过时光。",
    "三餐四季平凡日常往复，柴米油盐琐碎，这便是人间生活。",
    "漫漫人生一路向前行走，平安健康活着，便是最大的幸运。",
    "表面装作元气满满奔赴日常，实则内心慵懒，毫无动力可言。",
    
    # 社交类
    "闲暇夜晚相聚时刻来临，满心欢喜，三番邀约好友一同吃饭。",
    "沉闷夜晚无需独自宅家，闲暇有空，不妨出门相聚玩乐。",
    "闲暇空余热闹时刻到来，相聚群聊闲谈，轻松畅聊趣事。",
    "邀约许久未见挚友同行，奔赴美好时光，一同欢乐尽兴。",
    "抛开整日沉闷宅家生活，走出房门，尽情享受户外欢乐。",
    "空闲时光邀约好友小聚，短暂逃离忙碌，舒心放松身心。",
    "日常趣事八卦时刻开启，闲谈世间小事，共享欢乐时光。",
    "夜色闲暇静下心来闲谈，细数今日琐事，分享生活点滴。",
    "积攒整日生活委屈烦恼，此刻尽情吐槽，舒缓内心烦闷。",
    "热闹群聊温馨氛围满溢，问候群内好友，皆是温暖相伴。",
    
    # 自我鼓励类
    "脚踏实地认真度过日常，每一份坚持忙碌，都是努力的证明。",
    "奔波在平凡生活路途，平凡打工人，每日都要给自己加油。",
    "怀揣自信勇敢奔赴生活，相信自身能力，万事皆可从容应对。",
    "生活路途漫漫崎岖不平，始终坚守本心，长久坚持终有收获。",
    "不必追求瞬间巨大蜕变，日复一日积累，每日微小亦是进步。",
    "回望今日所有点滴付出，事事尽力而为，今日表现值得肯定。",
    "认可自身所有辛苦付出，平凡日常亦闪光，大方为自己点赞。",
    "放下今日所有遗憾烦恼，心怀温柔期许，崭新明日定会更好。",
    "历经生活所有琐碎风雨，心怀暖意，时刻保持温柔微笑。",
    "平淡日常也需浪漫点缀，认真对待生活，生活自有仪式感。",
    
    # 佛系类
    "世间万事皆有自身缘分，不慌不忙不强求，一切顺其自然。",
    "淡然从容度过上班日常，安稳奔赴下班，万事皆随遇而安。",
    "生活琐事不必过分纠结，得失皆是寻常，凡事都不必在意。",
    "抛开生活所有焦虑浮躁，遇事心平气和，始终保持从容淡定。",
    "面对生活繁杂纷纷扰扰，稳住自身心态，不骄不躁不慌张。",
    "人生不必事事苛求完美，不必过分较真，随心自在便足矣。",
    "生活本就没有标准答案，抛开所有执念，平安开心就好。",
    "所有艰难坎坷终会过去，时光自有答案，一切都会慢慢变好。",
    "不必事事追求极致圆满，生活不必严苛，差不多舒心就好。",
    "人生岁月短暂匆匆而过，珍惜当下每刻，尽情享受好时光。",
    
    # 实用类
    "忙碌一日夜晚闲暇时分，别忘了及时给手机补充电量。",
    "奔波整日身心容易疲惫，三餐不可敷衍，记得好好吃晚餐。",
    "居家日常花草需要呵护，闲暇空闲时刻，记得细心浇灌。",
    "生活居家琐碎日常打理，积攒生活垃圾，记得及时清理倒掉。",
    "每日衣物积攒需要整理，闲暇空余时间，记得动手清洗衣物。",
    "居家空间杂乱需要规整，抽空收拾房间，还原整洁温馨。",
    "工作文件资料尤为重要，日常妥善留存，记得定时备份文件。",
    "结束整日办公忙碌时刻，离开工位之前，记得细心关闭电脑。",
    "天气变幻莫测难以预料，出门在外时刻，随身记得带上雨伞。",
    "奔波生活兼顾所有琐事，万事之余最重要，记得好好爱自己。"
]

# 周五文案（周末预告类，10条）
FRIDAY_MESSAGES = [
    "平淡工作日悄然流逝，美好假期渐近，惬意周末即将抵达。",
    "再咬牙坚持忙碌几日时光，熬过工作日，轻松周末就到来。",
    "满心期待美好周末来临，脑海思绪纷飞，好奇周末该做何事。",
    "难得闲暇周末即将到来，邀约身边好友，一同奔赴欢乐时光。",
    "终于告别早起忙碌日常，周末无需赶早，安心睡个自然懒觉。",
    "漫长工作日终于要结束，满心好奇探寻，周末该去往何处游玩。",
    "辛苦忙碌积攒所有疲惫，周末时光来临，奔赴丰盛美食盛宴。",
    "抛开所有工作束缚烦恼，迎来自由周末，尽情放肆欢乐玩耍。",
    "挣脱工作日紧绷的束缚，无琐事无忙碌，周末自在舒适畅快。",
    "熬过漫长枯燥工作日，迎来专属闲暇，愿整个周末轻松愉快。"
]

# 周末文案（周六周日，50条）
WEEKEND_MESSAGES = [
    # 周末快乐类
    "告别一周辛苦忙碌日常，迎来悠闲周末，尽情欢快自在玩乐。",
    "挣脱工作日早起的束缚，周末安然入眠，一觉睡到自然苏醒。",
    "褪去整日所有工作疲惫，闲暇周末来临，处处皆是舒心畅快。",
    "一周紧绷生活正式落幕，周末专属自由，世间快乐至上万岁。",
    "抛开所有工作任务琐事，周末无需劳作，悠闲日常格外舒心。",
    "解锁周末无拘无束时光，无需被琐事约束，随心肆意游玩。",
    "积攒一周疲惫尽数消散，迎来美好周末，只管尽情开心玩耍。",
    "完美避开所有加班事宜，闲暇周末无忧，满心皆是轻松愉悦。",
    "结束漫长一周忙碌奔波，正式解锁周末，悠闲生活模式开启。",
    "一周辛劳全部到此结束，周末氛围温柔，整日心情明媚美好。",
    
    # 吃喝类
    "难得周末闲暇美好时光，精心筹备盛宴，丰盛美食尽数安排。",
    "周末惬意时光搭配烟火，奔赴舌尖美味，火锅烧烤即刻出发。",
    "闲暇周末需要甜意治愈，一杯醇香奶茶，驱散所有生活枯燥。",
    "辛苦忙碌整整一个星期，周末理应优待，三餐饮食丰盛精致。",
    "人间烟火美食温柔治愈，世间万般美味，每一份都不可辜负。",
    "专属吃货的快乐周末来临，奔赴各类美食，尽享舌尖欢喜。",
    "抛开所有身材焦虑烦恼，周末无忧无虑，只管尽情开心吃喝。",
    "闲暇周末好友相聚时刻，温情相伴同行，愉快相约共享美食。",
    "周末解锁各类舌尖美味，奔赴烟火三餐，美味佳肴接连品尝。",
    "一周辛苦无需克制身材，周末放松身心，暂且放下减肥计划。",
    
    # 玩乐类
    "挣脱一周工作紧绷状态，闲暇时光到来，专属游戏时刻开启。",
    "抛开所有日常琐碎烦恼，沉浸剧集世界，开启悠闲追剧模式。",
    "美好周末时光尽情释放，抛开所有拘束，欢乐氛围贯穿整日。",
    "沉闷宅家不如出门相聚，闲暇有空之时，邀约好友出门游玩。",
    "无需奔赴忙碌工作琐事，周末专属自由，全部时光只用来玩乐。",
    "周末闲暇闲暇惬意时刻，奔赴影院光影，共赏精彩影片时光。",
    "好友相聚热闹氛围拉满，奔赴欢唱歌房，放声歌唱尽情愉悦。",
    "闲暇周末好友齐聚相伴，组队并肩游戏，畅快开黑享受欢乐。",
    "积攒一周沉闷尽数消散，迎来自由周末，尽情享受狂欢时刻。",
    "无工作无琐事无拘束烦恼，周末时光温柔，放肆尽情享受欢乐。",
    
    # 懒散类
    "终于迎来轻松闲暇周末，抛开所有忙碌，安心慵懒躺平度日。",
    "告别出门奔波繁杂事宜，解锁居家时光，舒适宅家模式开启。",
    "褪去一周所有疲惫奔波，窝于柔软角落，惬意慵懒放松身心。",
    "无需早起赶工匆忙生活，周末悠然自在，安心沉睡享受好梦。",
    "闲暇慵懒周末随心生活，放松自身状态，偶尔随性慵懒度日。",
    "一周紧绷身心尽数舒展，周末慵懒自在，悠闲度过闲散时光。",
    "三餐温饱日常简单安稳，周末无需奔波，自在清闲慵懒度日。",
    "沉浸手机世界消磨时光，抛开外界纷扰，悠闲滑动浏览日常。",
    "解锁周末沉浸式追剧时光，抛开所有琐事，沉浸精彩剧情之中。",
    "放下所有计划与忙碌琐事，周末无忧无虑，整日悠闲无所事事。",
    
    # 外出类
    "久居室内身心容易沉闷，闲暇出门漫步，呼吸清新自然空气。",
    "美好周末闲暇时光充裕，内心满心好奇，思索外出游玩去处。",
    "告别室内沉闷封闭生活，奔赴山野户外，登高爬山舒展身心。",
    "抛开一周居家枯燥日常，悠闲漫步街巷，轻松自在出门逛街。",
    "周末闲暇奔赴光影世界，走进温馨影院，静心观赏精彩影片。",
    "邀约许久未见亲密好友，温情相伴相聚，一同赴约温馨聚餐。",
    "挣脱室内沉闷束缚生活，奔赴广阔户外，参与各类休闲活动。",
    "卸下一周工作全部疲惫，奔赴远方风光，踏上轻松短途旅行。",
    "闲暇周末远离城市喧嚣，漫步公园林间，享受自然温柔风光。",
    "奔赴海边温柔晚风海景，看潮起潮落，治愈一周所有不开心。",
    
    # 自我奖励类
    "辛苦忙碌整整一周时光，闲暇周末来临，好好犒劳辛苦自己。",
    "日常奔波多有身心疲惫，周末温柔以待，用心善待自身生活。",
    "一周辛劳值得美好回馈，解锁闲暇时光，随心自在逛街购物。",
    "舒缓一周积攒身心疲惫，享受温柔养护，惬意体验舒适 SPA。",
    "褪去所有工作紧绷压力，抛开繁杂琐事，静下心来舒缓放松。",
    "不负每日奔波辛苦付出，把握周末闲暇，认真享受生活美好。",
    "生活奔波始终温柔前行，闲暇周末时刻，用心珍视好好爱己。",
    "所有努力皆有温柔回馈，周末专属时刻，送上自身一份奖励。",
    "熬过一周繁琐忙碌日常，奔赴舌尖盛宴，享用一顿丰盛美食。",
    "告别早起匆忙紧绷生活，周末悠闲自在，安心睡足慵懒懒觉。",
    
    # 社交类
    "难得周末空闲时光充裕，邀约知心好友，一同出门欢乐游玩。",
    "一周未见好友甚是想念，闲暇相聚相伴，热闹聚会即刻出发。",
    "温馨闲暇周末温情时刻，好友相伴同行，愉快相约共享美食。",
    "抛开一周独自忙碌日常，邀约挚友相伴，共度周末欢乐时光。",
    "闲暇周末抛开所有烦恼，围坐闲谈日常，分享生活点滴趣事。",
    "漫长一周分隔许久未见，趁着周末闲暇，奔赴与好友相见。",
    "解锁周末专属社交时光，相聚知己好友，畅谈生活喜怒哀乐。",
    "闲暇空余好友相约小聚，抛开生活疲惫，奔赴轻松欢乐局。",
    "周末热闹氛围温馨满溢，好友齐聚相伴，开启欢乐轻松派对。",
    "美好闲暇周末温情相聚，亲友相伴同行，温馨愉快共享聚餐。",
    
    # 学习类（稍微正经一点）
    "忙碌工作之余不忘成长，周末闲暇时光，静心学习新鲜事物。",
    "远离浮躁喧嚣日常琐碎，沉浸书香世界，闲暇周末静心阅读。",
    "日常奔波亦要自我提升，把握周末时光，充实自身丰富内在。",
    "抛开一周工作忙碌琐事，规划空闲时间，专属静心学习时光。",
    "平日忙碌无暇提升自我，周末闲暇充裕，静下心来充实自己。"
]

def get_token(app_id, app_secret):
    import time

    url = "https://accounts.feishu.cn/oauth/v3/token"
    headers = {
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8"
    }
    payload = {
        "grant_type": "client_credentials",
        "client_id": app_id,
        "client_secret": app_secret,
    }

    max_attempts = 3

    def fail(reason):
        print(f"❌ 获取 Token 失败：{reason}")
        sys.exit(1)

    for attempt in range(1, max_attempts + 1):
        retry_reason = None

        try:
            response = requests.post(
                url,
                headers=headers,
                data=payload,
                timeout=(10, 30),
                allow_redirects=False,
            )
        except (requests.Timeout, requests.ConnectionError) as exc:
            retry_reason = f"网络请求异常（{type(exc).__name__}）"
        except requests.RequestException as exc:
            fail(f"请求异常（{type(exc).__name__}）")
        else:
            status = response.status_code
            content_type = response.headers.get(
                "Content-Type", ""
            ).split(";", 1)[0].strip().lower()

            if status == 429 or 500 <= status <= 599:
                retry_reason = (
                    f"接口限流或服务端异常；HTTP={status}, "
                    f"Content-Type={content_type or '未提供'}, "
                    f"响应长度={len(response.content)} 字节"
                )
            elif not 200 <= status < 300:
                fail(
                    f"HTTP 状态异常；HTTP={status}, "
                    f"Content-Type={content_type or '未提供'}, "
                    f"响应长度={len(response.content)} 字节"
                )
            else:
                try:
                    data = response.json()
                except ValueError:
                    retry_reason = (
                        f"接口返回非 JSON；HTTP={status}, "
                        f"Content-Type={content_type or '未提供'}, "
                        f"响应长度={len(response.content)} 字节"
                    )
                else:
                    if not isinstance(data, dict):
                        fail("接口返回 JSON，但结构不是对象")

                    code = data.get("code")
                    if code != 0:
                        fail(
                            "飞书业务错误 "
                            f"code={code}, "
                            f"error={data.get('error', '未提供')}, "
                            f"error_description={data.get('error_description', '未提供')}"
                        )

                    token = data.get("access_token")
                    if not isinstance(token, str) or not token.strip():
                        fail("接口返回成功，但缺少 access_token")

                    print(
                        "✅ 新版 Token 获取成功，有效期："
                        f"{data.get('expires_in', '未知')} 秒"
                    )
                    return token

        if attempt < max_attempts:
            delay = 2 ** attempt
            print(
                f"⚠️ {retry_reason}；"
                f"{delay} 秒后重试（{attempt}/{max_attempts}）"
            )
            time.sleep(delay)
        else:
            fail(f"{retry_reason}；已尝试 {max_attempts} 次")

def get_chats(token):
    url = "https://open.feishu.cn/open-apis/im/v1/chats"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    params = {"page_size": 50, "user_id_type": "open_id"}
    
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    
    if data.get("code") != 0:
        print(f"❌ 获取群聊列表失败: {data.get('msg')}")
        sys.exit(1)
    
    return data.get("data", {}).get("items", [])

def create_card(message, is_weekend, day_type):
    """创建飞书卡片"""
    
    # 调试：打印时间信息
    now_device = datetime.now()
    now_utc = datetime.now(timezone.utc)
    
    print(f"🔍 调试信息：")
    print(f"    设备时间（datetime.now()）: {now_device}")
    print(f"    UTC 时间（datetime.now(timezone.utc)）: {now_utc}")
    print(f"    计算的北京时间: {(now_utc + timedelta(hours=8)).strftime('%Y-%m-%d %H:%M')}")
    print(f"    日期类型: {day_type}")
    
    # 根据日期类型选择不同的主题色和图标
    if day_type == "weekend":
        title = "🎉 下班啦！快跑呀！！！"
        color = "green"
        icon = "🌞"
    elif day_type == "friday":
        title = "🎊 下班啦！快跑呀！！！"
        color = "purple"
        icon = "🎈"
    else:
        title = "🌅 下班啦！快跑呀！！！"
        color = "blue"
        icon = "💼"
    
    # 获取当前时间（UTC）
    now = datetime.now(timezone.utc)  # 获取真正的 UTC 时间
    # 北京时间 = UTC + 8
    beijing_time = (now + timedelta(hours=8)).strftime("%Y-%m-%d %H:%M")
    
    card = {
        "config": {
            "wide_screen_mode": True
        },
        "header": {
            "title": {
                "content": f"{icon} {title}",
                "tag": "plain_text"
            },
            "template": color
        },
        "elements": [
            {
                "tag": "div",
                "text": {
                    "content": message,
                    "tag": "lark_md"
                }
            },
            {
                "tag": "hr"
            },
            {
                "tag": "div",
                "text": {
                    "content": f"⏰ 发送时间：{beijing_time}",
                    "tag": "plain_text"
                }
            }
        ]
    }
    
    return card

def send_message(token, chat_id, message, is_weekend, day_type):
    """发送消息（卡片格式）"""
    url = "https://open.feishu.cn/open-apis/im/v1/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    params = {"receive_id_type": "chat_id"}
    
    # 创建卡片
    card = create_card(message, is_weekend, day_type)
    
    payload = {
        "receive_id": chat_id,
        "msg_type": "interactive",
        "content": json.dumps(card)
    }
    
    response = requests.post(url, headers=headers, params=params, json=payload)
    data = response.json()
    code = data.get("code", -1)
    msg = data.get("msg", "unknown")
    
    if code == 0:
        print(f"    ✅ 发送成功")
        return True
    else:
        print(f"    ❌ 发送失败: 错误码={code}, 错误信息={msg}")
        return False

def get_day_type():
    """获取日期类型（北京时间）"""
    now = datetime.now(timezone.utc)  # 使用 UTC 时间
    weekday = now.weekday()  # 0=周一, 6=周日
    
    # 北京时间: (weekday + 1) % 7
    beijing_weekday = (weekday + 1) % 7
    
    # 0=周日, 6=周六 是周末
    if beijing_weekday == 0 or beijing_weekday == 6:
        return "weekend"  # 周六周日
    elif beijing_weekday == 5:
        return "friday"  # 周五
    else:
        return "weekday"  # 周一到周四

def main():
    app_id = os.environ.get("FEISHU_APP_ID")
    app_secret = os.environ.get("FEISHU_APP_SECRET")
    
    if not app_id or not app_secret:
        print("❌ 缺少 FEISHU_APP_ID 或 FEISHU_APP_SECRET 环境变量")
        sys.exit(1)
    
    print("🔑 获取飞书 Token...")
    token = get_token(app_id, app_secret)
    print("✅ Token 获取成功")
    
    print("📋 获取群聊列表...")
    chats = get_chats(token)
    print(f"✅ 找到 {len(chats)} 个群聊")
    
    if len(chats) == 0:
        print("❌ 没有找到任何群聊")
        sys.exit(1)
    
    # 获取日期类型
    day_type = get_day_type()
    
    # 根据日期类型选择文案
    if day_type == "weekend":
        print("📅 今天是周末（周六/周日）")
        messages = WEEKEND_MESSAGES
        is_weekend = True
    elif day_type == "friday":
        print("📅 今天是周五")
        messages = FRIDAY_MESSAGES
        is_weekend = False
    else:
        print(f"📅 今天是工作日（周一到周四）")
        messages = WORKDAY_MESSAGES
        is_weekend = False
    
    # 随机选择一条消息
    message = random.choice(messages)
    print(f"📝 选中的消息: {message}")
    
    print("📤 开始发送消息...")
    
    success_count = 0
    fail_count = 0
    
    for chat in chats:
        chat_id = chat.get("chat_id")
        chat_name = chat.get("name", "未命名")
        
        print(f"  发送到「{chat_name}」...")
        
        if send_message(token, chat_id, message, is_weekend, day_type):
            success_count += 1
        else:
            fail_count += 1
    
    print("=" * 32)
    print(f"✅ 成功: {success_count} 个群聊")
    print(f"❌ 失败: {fail_count} 个群聊")
    print("=" * 32)

if __name__ == "__main__":
    main()
