import json,html
PL='PLy3tHh4jqcMRe5XBHuHlr4GJH7c70bWPL'
IMG='__IMG__'
CSS='''.Grid-row-wrapper{width:100%!important;max-width:none!important;padding:0!important;margin:0!important;}
.Grid-row-wrapper .Grid-row,.Grid-row-wrapper .Grid-item,.Grid-row-wrapper .Grid-item-content{width:100%!important;max-width:none!important;padding:0!important;margin:0!important;}
.pdc h1,.pdc h2,.pdc h3,.pdc p{padding:0!important;}
.pdc a.btn{border-radius:9999px!important;border:0!important;}
.pdc .new{position:relative;}
.pdc .an{position:absolute;top:-160px;left:0;width:1px;height:1px;}
@media (max-width:1199px){.pdc .an{top:-56px;} }
.pdc{font-family:'Zapf Humanist','Noto Serif TC','Songti TC','STSongti-TC-Regular','PMingLiU',serif;color:#1c1b1b;font-size:15px;line-height:2;background:#f7f7f5;text-align:left;}
.pdc h1,.pdc h2,.pdc h3,.pdc p,.pdc a,.pdc span{font-family:'Zapf Humanist','Noto Serif TC','Songti TC','STSongti-TC-Regular','PMingLiU',serif!important;}
.pdc .in{max-width:1144px;margin:0 auto;padding:0 72px;box-sizing:border-box;}
.pdc p{margin:0;font-size:15px;line-height:2;letter-spacing:1px;color:#383838;text-align:left;}
.pdc h1{margin:0 0 22px;font-weight:700;color:#1c1b1b;text-align:left;font-size:40px;line-height:1.45;letter-spacing:4px;}
.pdc h1 .k{display:block;font-size:18.4px;line-height:1.6;letter-spacing:2px;font-weight:400;}
.pdc h1 .n{display:block;font-weight:700;}
.pdc h1 .n.q{margin-left:-20px;}
.pdc h2{margin:0;font-size:30px;line-height:1.5;font-weight:700;letter-spacing:2px;color:#1c1b1b;text-align:left;}
.pdc h3{margin:0 0 6px;font-size:20px;line-height:1.6;letter-spacing:1.2px;font-weight:700;color:#1c1b1b;text-align:left;}
.pdc .hero{padding:48px 0 60px;}
.pdc .hero .in{display:flex;align-items:center;}
.pdc .hero .tx{flex:1 1 0;min-width:0;}
.pdc .hero .im{flex:0 0 38%;max-width:380px;margin-right:56px;}
.pdc .hero .im img{display:block;width:100%;height:auto;margin:0;}
.pdc a.btn{display:inline-block;box-sizing:border-box;background:#333240;color:#f7f7f5!important;text-decoration:none!important;text-align:center;font-size:16px;letter-spacing:1.5px;line-height:24px;padding:14px 36px;border-radius:9999px;}
.pdc a.btn:hover{background:#1c1b1b;}
.pdc .hero .btn{margin:26px 0;}
.pdc p.pt{font-size:14px;line-height:22px;color:#5f5e5a;margin:0 0 10px;}
.pdc .pl{display:flex;flex-wrap:wrap;justify-content:space-between;border-top:1px solid #d9d8d3;}
.pdc .pl a{display:flex;align-items:center;width:32%;white-space:nowrap;box-sizing:border-box;color:#1c1b1b!important;text-decoration:none!important;font-size:15px;line-height:24px;letter-spacing:.5px;padding:12px 0;border-bottom:1px solid #d9d8d3;}
.pdc .pl a:hover,.pdc .ep a.t:hover{color:#3f7a48!important;}
.pdc .pl a img{display:block;width:26px!important;height:26px!important;margin:0 9px 0 0!important;flex:0 0 26px;}
.pdc .new{background:#fff;border-top:1px solid #d9d8d3;border-bottom:1px solid #d9d8d3;padding:68px 0;}
.pdc .new .in,.pdc .un{display:flex;}
.pdc .new .in{align-items:center;}
.pdc .sd{flex:0 0 280px;margin-right:56px;}
.pdc .sd h2{margin-bottom:12px;}
.pdc .sd p{color:#5f5e5a;}
.pdc .mn{flex:1 1 0;min-width:0;}
.pdc .vd{position:relative;width:100%;height:0;padding-top:56.25%;background:#fffffd;}
.pdc .vd iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0;}
.pdc .st{padding:80px 0 88px;}
.pdc .un{padding-top:46px;}
.pdc .un .mn{border-bottom:1px solid #d9d8d3;}
.pdc .ep{display:flex;padding:14px 0;border-top:1px solid #d9d8d3;}
.pdc .ep .e{flex:0 0 74px;font-size:14px;line-height:28px;color:#5f5e5a;}
.pdc .ep .c{flex:1 1 0;min-width:0;}
.pdc .ep a.t{display:block;color:#1c1b1b!important;text-decoration:none!important;font-size:17px;line-height:28px;letter-spacing:.8px;}
.pdc a.x{display:inline-block;color:#3f7a48!important;font-size:14px;line-height:22px;letter-spacing:.5px;padding:4px 0;text-decoration:underline!important;}
.pdc .ep .d{flex:0 0 auto;margin-left:18px;font-size:14px;line-height:28px;color:#5f5e5a;}
.pdc .of{background:#fdf3ea;padding:54px 0;}
.pdc .of .in{display:flex;align-items:center;justify-content:space-between;}
.pdc .of .o1{flex:1 1 0;min-width:0;margin-right:56px;}
.pdc .of h2{margin-bottom:8px;}
.pdc.lt h1{font-size:38px;letter-spacing:.5px;}
.pdc.lt h1 .k,.pdc.lt h2,.pdc.lt h3,.pdc.lt p,.pdc.lt a.btn,.pdc.lt .ep a.t,.pdc.lt a.x,.pdc.lt .pl a{letter-spacing:.2px;}
.pdc.lt h2{font-size:28px;}
.pdc a:focus-visible{outline:2px solid #3f7a48;outline-offset:3px;}
@media (max-width:960px){.pdc .in{padding:0 48px;}
.pdc .hero .im,.pdc .sd{margin-right:36px;}
.pdc .sd{flex-basis:220px;} }
@media (max-width:1040px){.pdc .pl a{width:47%;} }
@media (max-width:360px){.pdc .pl a{white-space:normal;} }
@media (max-width:768px){.pdc .in{padding:0 24px;}
.pdc .hero{padding:24px 0 44px;}
.pdc .hero .in,.pdc .new .in,.pdc .un,.pdc .of .in{display:block;}
.pdc .hero .im{width:240px;margin:0 auto 20px;}
.pdc h1,.pdc.lt h1{font-size:32px;letter-spacing:1px;}
.pdc h1 .n.q{margin-left:-16px;}
.pdc h1 .k{font-size:17px;}
.pdc h2,.pdc.lt h2{font-size:26px;}
.pdc a.btn{display:block;width:100%;}
.pdc .pl a{width:47%;}
.pdc .new{padding:42px 0;}
.pdc .sd{margin:0 0 20px;}
.pdc .st{padding:50px 0 54px;}
.pdc .un{padding-top:38px;}
.pdc .un .sd{margin-bottom:14px;}
.pdc .ep .e{flex:0 0 62px;}
.pdc .ep a.t{font-size:16px;}
.pdc .ep .d{margin-left:12px;}
.pdc .of{padding:42px 0;}
.pdc .of .o1{margin:0 0 24px;} }'''
P=[('Apple Podcasts','https://podcasts.apple.com/podcast/id1547388471'),('Spotify','https://open.spotify.com/show/1oldEojJmOtNSUnXxgKx5A'),('YouTube','https://www.youtube.com/playlist?list='+PL),('KKBOX','https://podcast.kkbox.com/channel/SlifJ8TREozzNmcWnk'),('SoundOn','https://player.soundon.fm/p/7608c0fb-be98-465c-9318-f041d8b36845'),('MixerBox','https://www.mbplayer.com/podcast/1458400')]
IC={'Apple Podcasts':'6b34c285dd43fe0014a500b2','Spotify':'6b34c286421422000b992fe7','YouTube':'6b34c286bce7d52e35804428','KKBOX':'6b34c287c58dec298d5740bb','SoundOn':'6b34c2874416220e0c501e7c','MixerBox':'6b34c28893f0e2349f97ef30'}
def ico(n): return f'<img src="https://img.shoplineapp.com/media/image_clips/{IC[n]}/original.png" alt="" width="26" height="26">'
E=[[('EP290','18:43','MhrQGqY-zLg'),('EP282','26:00','hgMsFx7EBdg'),('EP295','15:46','4x_k9B6SauI','/blog/posts/tea-expired')],
[('EP297','21:07','H9PvagzGMwA'),('EP294','28:03','fDYBOFwwA_w','/blog/posts/tieguanyin'),('EP288','21:44','fvOwzHU5cfE')],
[('EP84','21:40','6p2yXwgzttk'),('EP92','22:41','vBagLH5_EzA'),('EP99','14:27','8mCuagzjwFM','/blog/posts/white-tea-benefit')],
[('EP298','19:07','yPyxOL-dmC8','/pages/founder-article'),('EP296','27:33','RLiFTVf7fbU','/pages/founder-26nov'),('EP291','28:56','UI56w5MnCTI','/pages/founder-26oct')]]
# k,n,intro,play,plat,new,newp,start, units[(title,desc,[3 eps],{idx:linktext})], more, of,ofp,shop, alt, seo_title, seo_desc
T={}
T['zh-hant']=dict(k='京盛宇 Podcast',n='《台灣茶你好》',i='2020 年底開播，由京盛宇創辦人林昱丞（林桑）與 Chloe 主持，聊茶知識、茶風味，也聊日常裡的體會。多數單集約 15 到 30 分鐘，剛好一壺茶的時間。',play='播放最新一集',plat='在常用的平台收聽',new='最新單集',newp='新節目上架後會自動排在最前面。點播放器裡的播放清單，可以往前找每一集。',start='第一次聽，從這裡開始',more='延伸閱讀：',
u=[('第一次泡茶就上手','從零開始泡一壺茶，水溫、茶量、茶具一次講清楚。',['掌握泡茶的七大原則','避開五種常見的泡茶失誤','同一包茶，第二泡就沒那麼好喝？'],'茶葉怎麼保存'),
('茶風味的 100 個秘密','一集認識一種風味，慢慢找到自己喜歡的那一杯。',['如何找到喜歡的茶風味？','「鐵觀音」是茶名還是工藝？','紅茶跟紅烏龍差在哪？'],'鐵觀音完整解析'),
('經典回顧','重新聽一次早期的好內容，第一次收聽也適合。',['超直覺的「顏色選茶法」','高山茶憑什麼這麼貴？','台灣罕見的「白茶」是什麼？'],'白茶是什麼茶？'),
('林桑的生活體會','從《道德經》、家人與日常，聊聊一杯茶之外的事。',['死而不亡者壽','至譽無譽','十七週年：慢就是快'],'創辦人專欄')],
of='聽眾專屬 95 折',ofp='優惠代碼放在各平台的節目介紹裡。聽完找到想喝的茶，結帳時輸入即可使用。',shop='選購台灣茶',alt='《台灣茶你好》節目插畫：正在泡茶的林桑',st='《台灣茶你好》Podcast｜京盛宇 Jing Sheng Yu',sd='《台灣茶你好》是京盛宇的台灣茶 Podcast，2020 年底開播，由創辦人林昱丞與 Chloe 主持。從泡茶入門、茶風味到生活體會，多數單集約 15 到 30 分鐘，可在 Apple Podcasts、Spotify、YouTube、KKBOX 等平台收聽。')
T['en']=dict(k='Jing Sheng Yu Podcast',n='Hello Taiwanese Tea',i='On air since late 2020 and hosted by Jing Sheng Yu founder Yu-Cheng Lin and Chloe, the show covers tea knowledge, tea flavors and reflections on everyday life. Most episodes run 15 to 30 minutes, about the time it takes to enjoy a pot of tea. The show is in Mandarin Chinese.',play='Play the latest episode',plat='Listen on your favorite platform',new='Latest episode',newp='New episodes appear first automatically. Open the playlist inside the player to browse earlier ones.',start='New here? Start with these',more='Read more: ',
u=[('Brewing Tea for the First Time','Brew a pot from scratch: water temperature, amount of tea and teaware, all explained.',['The seven principles of brewing tea','Five common brewing mistakes to avoid','Same pack of tea: why is the second brew less impressive?'],'How to store tea'),
('100 Secrets of Tea Flavor','One flavor per episode, until you find the cup you love.',['How do you find a tea flavor you like?','Is “Tie Guan Yin” a tea or a craft?','Black tea and red oolong: what is the difference?'],'A complete guide to Tie Guan Yin'),
('Classic Replays','Good early episodes worth hearing again, and easy for new listeners too.',['Choosing tea intuitively by color','Why is high mountain tea so expensive?','What is Taiwan’s rare white tea?'],'What is white tea?'),
('Reflections on Life','Thoughts beyond the teacup, from the Tao Te Ching, family and everyday life.',['Those who die but are not forgotten live on','The highest honor needs no praise','Our 17th anniversary: slow is fast'],None)],
of='5% off for listeners',ofp='The discount code is in the show description on each platform. Find a tea you would like to try and enter the code at checkout.',shop='Shop Taiwanese tea',alt='Illustration of the podcast host pouring tea',st='Hello Taiwanese Tea Podcast | Jing Sheng Yu',sd='Hello Taiwanese Tea is the Mandarin-language podcast by Jing Sheng Yu, hosted by founder Yu-Cheng Lin and Chloe since late 2020. Brewing basics, tea flavors and everyday reflections, mostly 15 to 30 minutes per episode.')
T['ja']=dict(k='京盛宇 ポッドキャスト',n='『台湾茶你好』',i='2020年末にスタートした、京盛宇の創業者・林昱丞とChloeがお届けする番組です。お茶の知識や風味、日々の暮らしの気づきを語ります。多くの回は15〜30分ほど、ちょうど一壺のお茶を楽しむ時間です。番組は中国語でお届けしています。',play='最新エピソードを再生',plat='お好きなプラットフォームで聴く',new='最新エピソード',newp='新しい回は自動的に先頭に表示されます。プレーヤー内の再生リストから過去の回も選べます。',start='はじめての方は、ここから',more='関連記事：',
u=[('はじめてでも上手に淹れるお茶','湯温、茶葉の量、茶器まで、一壺のお茶をゼロから淹れる方法をご紹介します。',['お茶を淹れる七つの原則','よくある五つの失敗を避けるには','同じ茶葉なのに、二回目はおいしさが落ちる？'],'茶葉の保存方法'),
('お茶の風味 100の秘密','一回にひとつの風味を知り、お気に入りの一杯を見つけます。',['好みのお茶の風味を見つけるには？','「鉄観音」はお茶の名前？それとも製法？','紅茶と紅烏龍の違いは？'],'鉄観音の詳しい解説'),
('名作回をもう一度','初期の人気の内容をもう一度。はじめての方にもおすすめです。',['直感で選べる「色で選ぶお茶」','高山茶はなぜ高価なの？','台湾では珍しい「白茶」とは？'],'白茶とはどんなお茶？'),
('林さんの暮らしの気づき','『道徳経』や家族、日常から、一杯のお茶の先にある話を。',['死して亡びざる者は寿し','至誉は誉れなし','17周年：ゆっくりが、いちばん速い'],None)],
of='リスナー限定 5%オフ',ofp='割引コードは各プラットフォームの番組紹介に記載しています。気になるお茶が見つかったら、お会計時にご入力ください。',shop='台湾茶を選ぶ',alt='お茶を淹れる番組ホストのイラスト',st='ポッドキャスト『台湾茶你好』｜京盛宇',sd='『台湾茶你好』は、京盛宇の創業者・林昱丞とChloeが2020年末から中国語でお届けする台湾茶のポッドキャストです。お茶の淹れ方、風味、暮らしの気づきを、多くの回は15〜30分ほどでお楽しみいただけます。')
T['ko']=dict(k='경성우 팟캐스트',n='《대만차 안녕》',i='2020년 말에 시작한 방송으로, 경성우 창업자 Yu-Cheng Lin과 Chloe가 진행합니다. 차 지식과 차의 풍미, 일상에서 얻은 생각을 나눕니다. 대부분 15~30분 분량으로, 차 한 주전자를 즐기기에 알맞은 시간입니다. 방송은 중국어로 진행됩니다.',play='최신 에피소드 재생',plat='자주 쓰는 플랫폼에서 듣기',new='최신 에피소드',newp='새 에피소드는 자동으로 맨 앞에 표시됩니다. 플레이어의 재생목록에서 지난 에피소드도 찾을 수 있습니다.',start='처음이라면 여기서 시작하세요',more='더 읽기: ',
u=[('처음 우려도 능숙하게','물 온도, 찻잎의 양, 다구까지 차 한 주전자를 처음부터 우리는 방법을 알려 드립니다.',['차 우리기의 일곱 가지 원칙','흔히 하는 다섯 가지 실수 피하기','같은 차인데 두 번째는 왜 맛이 덜할까?'],'찻잎 보관 방법'),
('차 풍미의 100가지 비밀','한 회에 한 가지 풍미를 알아 가며, 마음에 드는 한 잔을 찾아 보세요.',['좋아하는 차의 풍미는 어떻게 찾을까?','「철관음」은 차 이름일까, 제다 공예일까?','홍차와 홍우롱은 무엇이 다를까?'],'철관음 완벽 해설'),
('다시 듣는 명작','초기의 좋은 내용을 다시 들려 드립니다. 처음 듣는 분께도 좋습니다.',['직관적인 「색으로 고르는 차」','고산차는 왜 비쌀까?','대만에서 보기 드문 「백차」란?'],'백차란 어떤 차일까?'),
('삶에서 얻은 생각','《도덕경》과 가족, 일상에서 찾은 차 한 잔 너머의 이야기입니다.',['죽어도 잊히지 않는 자는 오래 산다','최고의 영예에는 칭찬이 필요 없다','17주년: 느린 것이 빠른 것이다'],None)],
of='청취자 전용 5% 할인',ofp='할인 코드는 각 플랫폼의 방송 소개에 있습니다. 마시고 싶은 차를 찾으셨다면 결제할 때 입력해 주세요.',shop='대만차 쇼핑하기',alt='차를 따르는 팟캐스트 진행자 일러스트',st='팟캐스트 《대만차 안녕》｜경성우',sd='《대만차 안녕》은 경성우 창업자 Yu-Cheng Lin과 Chloe가 2020년 말부터 중국어로 진행하는 대만차 팟캐스트입니다. 차 우리는 법, 차의 풍미, 일상의 생각을 대부분 15~30분 분량으로 들려 드립니다.')
T['th']=dict(k='พอดแคสต์ Jing Sheng Yu',n='สวัสดีชาไต้หวัน',i='รายการเริ่มออกอากาศปลายปี 2020 ดำเนินรายการโดย Yu-Cheng Lin ผู้ก่อตั้ง Jing Sheng Yu และ Chloe พูดคุยเรื่องความรู้เกี่ยวกับชา รสชาติของชา และข้อคิดจากชีวิตประจำวัน ส่วนใหญ่ยาวราว 15–30 นาที พอดีกับเวลาดื่มชาหนึ่งกา รายการเป็นภาษาจีนกลาง',play='เล่นตอนล่าสุด',plat='ฟังบนแพลตฟอร์มที่คุณใช้',new='ตอนล่าสุด',newp='ตอนใหม่จะขึ้นเป็นอันดับแรกโดยอัตโนมัติ เปิดเพลย์ลิสต์ในเครื่องเล่นเพื่อเลือกฟังตอนก่อนหน้า',start='ฟังครั้งแรก เริ่มจากตรงนี้',more='อ่านเพิ่มเติม: ',
u=[('ชงชาครั้งแรกก็ทำได้ดี','ชงชาหนึ่งกาตั้งแต่เริ่มต้น อธิบายทั้งอุณหภูมิน้ำ ปริมาณใบชา และอุปกรณ์ชงชา',['หลัก 7 ประการของการชงชา','เลี่ยงข้อผิดพลาด 5 อย่างที่พบบ่อยในการชงชา','ชาห่อเดียวกัน ทำไมชงครั้งที่สองถึงไม่อร่อยเท่าเดิม?'],'วิธีเก็บรักษาใบชา'),
('100 ความลับของรสชาติชา','รู้จักหนึ่งรสชาติในแต่ละตอน แล้วค่อยๆ ค้นหาชาถ้วยที่คุณชอบ',['จะหารสชาติชาที่ชอบได้อย่างไร?','“Tie Guan Yin” คือชื่อชาหรือกรรมวิธี?','ชาแดงกับอู่หลงแดงต่างกันอย่างไร?'],'ทำความรู้จัก Tie Guan Yin อย่างละเอียด'),
('ย้อนฟังตอนคลาสสิก','เนื้อหาดีๆ จากช่วงแรกที่น่าฟังอีกครั้ง เหมาะกับผู้ฟังใหม่ด้วย',['เลือกชาง่ายๆ ด้วย “สี”','ทำไมชาภูเขาสูงถึงมีราคาแพง?','“ชาขาว” ที่หาได้ยากในไต้หวันคืออะไร?'],'ชาขาวคืออะไร?'),
('ข้อคิดจากชีวิต','เรื่องราวนอกเหนือจากชาหนึ่งถ้วย จากคัมภีร์เต้าเต๋อจิง ครอบครัว และชีวิตประจำวัน',['ผู้ที่ตายไปแต่ไม่ถูกลืม คือผู้มีอายุยืน','เกียรติยศสูงสุดไม่ต้องการคำสรรเสริญ','ครบรอบ 17 ปี: ช้าคือเร็ว'],None)],
of='ส่วนลด 5% สำหรับผู้ฟัง',ofp='รหัสส่วนลดอยู่ในคำแนะนำรายการของแต่ละแพลตฟอร์ม เมื่อพบชาที่อยากดื่ม ให้กรอกรหัสตอนชำระเงิน',shop='เลือกซื้อชาไต้หวัน',alt='ภาพประกอบผู้ดำเนินรายการกำลังรินชา',st='พอดแคสต์ สวัสดีชาไต้หวัน | Jing Sheng Yu',sd='พอดแคสต์ภาษาจีนกลางเรื่องชาไต้หวันของ Jing Sheng Yu ดำเนินรายการโดย Yu-Cheng Lin ผู้ก่อตั้ง และ Chloe ตั้งแต่ปลายปี 2020 พูดคุยเรื่องการชงชา รสชาติของชา และข้อคิดในชีวิต ส่วนใหญ่ตอนละ 15–30 นาที')
T['id']=dict(k='Podcast Jing Sheng Yu',n='Halo, Teh Taiwan',i='Mengudara sejak akhir 2020 dan dibawakan oleh pendiri Jing Sheng Yu, Yu-Cheng Lin, bersama Chloe. Acara ini membahas pengetahuan teh, cita rasa teh, dan renungan dari keseharian. Kebanyakan episode berdurasi 15 sampai 30 menit, pas untuk menikmati satu teko teh. Acara ini berbahasa Mandarin.',play='Putar episode terbaru',plat='Dengarkan di platform favorit Anda',new='Episode terbaru',newp='Episode baru otomatis muncul paling depan. Buka daftar putar di dalam pemutar untuk mencari episode sebelumnya.',start='Baru pertama kali? Mulai dari sini',more='Baca juga: ',
u=[('Pertama Kali Menyeduh Teh','Menyeduh satu teko dari nol: suhu air, takaran teh, dan peralatannya.',['Tujuh prinsip menyeduh teh','Lima kesalahan menyeduh yang sering terjadi','Teh yang sama, mengapa seduhan kedua kalinya kurang nikmat?'],'Cara menyimpan teh'),
('100 Rahasia Cita Rasa Teh','Kenali satu cita rasa di setiap episode, sampai Anda menemukan teh yang disukai.',['Bagaimana menemukan cita rasa teh yang Anda sukai?','“Tie Guan Yin”: nama teh atau teknik pembuatan?','Apa beda teh hitam dan oolong merah?'],'Panduan lengkap Tie Guan Yin'),
('Putar Ulang Episode Klasik','Isi menarik dari masa awal, cocok juga untuk pendengar baru.',['Memilih teh dengan mudah lewat warna','Mengapa teh pegunungan tinggi begitu mahal?','Apa itu teh putih yang langka di Taiwan?'],'Apa itu teh putih?'),
('Renungan Kehidupan','Cerita di luar secangkir teh, dari Tao Te Ching, keluarga, dan keseharian.',['Yang wafat tetapi tak terlupakan, panjang umurnya','Kehormatan tertinggi tidak butuh pujian','Ulang tahun ke-17: pelan itu cepat'],None)],
of='Diskon 5% untuk pendengar',ofp='Kode diskon ada di deskripsi acara di setiap platform. Setelah menemukan teh yang ingin dicoba, masukkan kodenya saat checkout.',shop='Belanja teh Taiwan',alt='Ilustrasi pembawa acara podcast sedang menuang teh',st='Podcast Halo, Teh Taiwan | Jing Sheng Yu',sd='Podcast berbahasa Mandarin tentang teh Taiwan dari Jing Sheng Yu, dibawakan pendirinya, Yu-Cheng Lin, dan Chloe sejak akhir 2020. Cara menyeduh, cita rasa teh, dan renungan keseharian, kebanyakan 15 sampai 30 menit.')
T['de']=dict(k='Jing Sheng Yu Podcast',n='„Hallo, Taiwan-Tee“',i='Seit Ende 2020 sprechen Yu-Cheng Lin, Gründer von Jing Sheng Yu, und Chloe über Teewissen, Teearomen und Gedanken aus dem Alltag. Die meisten Folgen dauern 15 bis 30 Minuten, gerade so lange wie eine Kanne Tee. Der Podcast ist auf Chinesisch (Mandarin).',play='Neueste Folge abspielen',plat='Auf Ihrer Plattform anhören',new='Neueste Folge',newp='Neue Folgen erscheinen automatisch an erster Stelle. Über die Playlist im Player finden Sie auch ältere Folgen.',start='Neu dabei? Beginnen Sie hier',more='Weiterlesen: ',
u=[('Zum ersten Mal Tee aufgießen','Eine Kanne Tee von Anfang an: Wassertemperatur, Teemenge und Teegeschirr einfach erklärt.',['Die sieben Grundsätze der Teezubereitung','Fünf häufige Fehler beim Aufgießen vermeiden','Gleiche Packung: Warum schmeckt der Tee beim zweiten Mal weniger gut?'],'Tee richtig aufbewahren'),
('100 Geheimnisse der Teearomen','In jeder Folge ein Aroma, bis Sie Ihre Lieblingstasse gefunden haben.',['Wie finde ich ein Teearoma, das mir gefällt?','Ist „Tie Guan Yin“ ein Tee oder ein Handwerk?','Schwarztee und roter Oolong: Was ist der Unterschied?'],'Tie Guan Yin ausführlich erklärt'),
('Klassiker neu gehört','Gute Inhalte aus der Anfangszeit, auch für neue Hörer geeignet.',['Tee intuitiv nach Farbe auswählen','Warum ist Hochgebirgstee so teuer?','Was ist Taiwans seltener weißer Tee?'],'Was ist weißer Tee?'),
('Gedanken aus dem Leben','Über die Teetasse hinaus: das Tao Te King, Familie und Alltag.',['Wer stirbt und nicht vergessen wird, lebt lange','Höchste Ehre braucht kein Lob','17 Jahre: Langsam ist schnell'],None)],
of='5 % Rabatt für Hörer',ofp='Den Rabattcode finden Sie in der Podcast-Beschreibung auf jeder Plattform. Geben Sie ihn an der Kasse ein, sobald Sie Ihren Tee gefunden haben.',shop='Taiwan-Tee entdecken',alt='Illustration des Podcast-Gastgebers beim Einschenken von Tee',st='Podcast „Hallo, Taiwan-Tee“ | Jing Sheng Yu',sd='Der chinesischsprachige Podcast über Taiwan-Tee von Jing Sheng Yu, moderiert von Gründer Yu-Cheng Lin und Chloe. Seit Ende 2020: Teezubereitung, Aromen und Gedanken aus dem Alltag, meist 15 bis 30 Minuten pro Folge.')
T['fr']=dict(k='Le podcast de Jing Sheng Yu',n='« Bonjour, thé de Taïwan »',i='Lancée fin 2020 et animée par Yu-Cheng Lin, fondateur de Jing Sheng Yu, et Chloe, l’émission parle de culture du thé, de saveurs et de réflexions du quotidien. La plupart des épisodes durent de 15 à 30 minutes, le temps d’une théière. L’émission est en chinois mandarin.',play='Écouter le dernier épisode',plat='Écouter sur votre plateforme',new='Dernier épisode',newp='Les nouveaux épisodes apparaissent automatiquement en premier. Ouvrez la playlist du lecteur pour retrouver les précédents.',start='Première écoute ? Commencez ici',more='À lire : ',
u=[('Réussir son premier thé','Préparer une théière en partant de zéro : température de l’eau, quantité de thé et ustensiles.',['Les sept principes de l’infusion','Cinq erreurs d’infusion courantes à éviter','Même sachet : pourquoi le thé est-il moins bon la deuxième fois ?'],'Bien conserver le thé'),
('100 secrets des saveurs du thé','Une saveur par épisode, jusqu’à trouver la tasse qui vous plaît.',['Comment trouver une saveur de thé qui vous plaît ?','« Tie Guan Yin » : un thé ou un savoir-faire ?','Thé noir et oolong rouge : quelle différence ?'],'Tout savoir sur le Tie Guan Yin'),
('Les classiques à réécouter','De bons épisodes des débuts, parfaits aussi pour une première écoute.',['Choisir son thé par la couleur, tout simplement','Pourquoi le thé de haute montagne est-il si cher ?','Qu’est-ce que le thé blanc, si rare à Taïwan ?'],'Qu’est-ce que le thé blanc ?'),
('Réflexions sur la vie','Au-delà de la tasse : le Tao Te King, la famille et le quotidien.',['Mourir sans être oublié, c’est vivre longtemps','L’honneur suprême se passe d’éloges','17 ans : la lenteur, c’est la vitesse'],None)],
of='5 % de réduction pour les auditeurs',ofp='Le code se trouve dans la description de l’émission sur chaque plateforme. Une fois votre thé choisi, saisissez-le au moment du paiement.',shop='Découvrir les thés de Taïwan',alt='Illustration de l’animateur du podcast en train de verser le thé',st='Podcast « Bonjour, thé de Taïwan » | Jing Sheng Yu',sd='Le podcast en mandarin sur le thé de Taïwan de Jing Sheng Yu, animé par son fondateur Yu-Cheng Lin et Chloe depuis fin 2020. Infusion, saveurs et réflexions du quotidien, le plus souvent en 15 à 30 minutes.')
def fx(o,l):
    if isinstance(o,str): return o.replace('’',"'").replace('„','»').replace('“','«' if l=='de' else '"').replace('”','"')
    if isinstance(o,dict): return {k:fx(v,l) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return type(o)(fx(v,l) for v in o)
    return o
# 中文字體會把彎引號撐成全形，拉丁語系改用直引號與 »«
for l in ('en','th','id','de','fr'): T[l]=fx(T[l],l)
NP={'zh-hant': ('新節目上架後會自動排在最前面。', '到 YouTube 看全部節目'), 'en': ('New episodes appear here first, automatically.', 'See all episodes on YouTube'), 'ja': ('新しい回は自動的に先頭に表示されます。', 'YouTubeで全エピソードを見る'), 'ko': ('새 에피소드는 자동으로 맨 앞에 표시됩니다.', 'YouTube에서 전체 에피소드 보기'), 'th': ('ตอนใหม่จะขึ้นเป็นอันดับแรกโดยอัตโนมัติ', 'ดูทุกตอนบน YouTube'), 'id': ('Episode baru otomatis muncul paling depan.', 'Lihat semua episode di YouTube'), 'de': ('Neue Folgen erscheinen automatisch an erster Stelle.', 'Alle Folgen auf YouTube ansehen'), 'fr': ('Les nouveaux épisodes apparaissent automatiquement en premier.', 'Voir tous les épisodes sur YouTube')}
for l in T: T[l]['newp'],T[l]['all']=NP[l]
e=lambda s:html.escape(s,quote=True)
def page(l,img=IMG):
    t=T[l];pre='' if l=='zh-hant' else '/'+l
    a=lambda c,u,x,ext=True:f'<a {c}href="{e(u)}"'+(' target="_blank" rel="noopener"' if ext else '')+f'>{e(x)}</a>'
    H=f'<style>{CSS}</style>\n<div class="pdc{"" if l in("zh-hant","ja") else " lt"}">'
    q=' q' if l in('zh-hant','ja','ko') else ''
    H+=f'<div class="hero"><div class="in"><div class="im"><img src="{img}" alt="{e(t["alt"])}" width="647" height="900"></div><div class="tx"><h1><span class="k">{e(t["k"])}</span> <span class="n{q}">{e(t["n"])}</span></h1><p>{e(t["i"])}</p>'
    H+=a('class="btn" ',f'{pre}/pages/podcast#latest',t['play'],False)+f'<p class="pt">{e(t["plat"])}</p><div class="pl">'+''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{ico(n)}<span>{n}</span></a>' for n,u in P)+'</div></div></div></div>'
    H+=f'<div class="new"><div class="an" id="latest"></div><div class="in"><div class="sd"><h2>{e(t["new"])}</h2><p>{e(t["newp"])}</p>'+a('class="x" ',P[2][1],t['all'])+f'</div><div class="mn"><div class="vd"><iframe src="https://www.youtube.com/embed/videoseries?list={PL}" title="{e(t["n"])}" width="560" height="315" frameborder="0" allowfullscreen="allowfullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe></div></div></div></div>'
    H+=f'<div class="st"><div class="in"><h2>{e(t["start"])}</h2>'
    for (ti,ds,eps,lk),es in zip(t['u'],E):
        H+=f'<div class="un"><div class="sd"><h3>{e(ti)}</h3><p>{e(ds)}</p></div><div class="mn">'
        for n,x in zip(eps,es):
            H+=f'<div class="ep"><span class="e">{x[0]}</span><div class="c">'+a('class="t" ',f'https://www.youtube.com/watch?v={x[2]}&list={PL}',n)+(a('class="x" ',pre+x[3],t['more']+lk,False) if len(x)>3 and lk else '')+f'</div><span class="d">{x[1]}</span></div>'
        H+='</div></div>'
    H+=f'</div></div><div class="of"><div class="in"><div class="o1"><h2>{e(t["of"])}</h2><p>{e(t["ofp"])}</p></div>'+a('class="btn" ',pre+'/products',t['shop'],False)+'</div></div></div>'
    return H
if __name__=='__main__':
    json.dump({l:{'c':page(l),'st':T[l]['st'],'sd':T[l]['sd']} for l in T},open('/home/user/repo/podcast_img/content.json','w'),ensure_ascii=False)
    for l in T: print(l,len(page(l)),len(T[l]['st']),len(T[l]['sd']));
    fc=open('/tmp/pod/f/package/index.css').read().replace('url(./files/','url(file:///tmp/pod/f/package/files/').replace('Noto Serif TC Variable','Noto Serif TC')
    for l in T: open(f'/tmp/pod/out/L_{l}.html','w').write(f'<!doctype html><html lang="{l}"><meta charset=utf-8><style>{fc}body{{margin:0}}</style>{page(l,"file:///home/user/pod/illust.jpg")}')
