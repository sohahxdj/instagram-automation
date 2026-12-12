# نوع ١٣ — كلمات لو همستيها له بالليل.. يدمنك
HOOK = dict(title="كلمات", sub="لو همستيها له بالليل", stamp="يدمنك", line="ويستناك كل ليلة", t_title=0.1, t_sub=0.45, shock=1.0, t_line=1.7, d=4.4)
ITEM_D = 6.2
ITEMS = [
  dict(n="١", bubble="ريحتك تجنني", pre="تصحّي فيه", hl="رجولته", react=[(3.4, "crown")], expr=[(1.0, "m", "shock"), (3.4, "m", "smile")]),
  dict(n="٢", bubble="ما أشبع منك أبداً", pre="يحس إنه", hl="مرغوب", react=[(1.3, "hearts")], expr=[(1.3, "m", "hearts"), (1.9, "w", "blush")]),
  dict(n="٣", bubble="أنت غير.. ولا أحد يشبهك", pre="يتعلق فيك", hl="ويغار عليك", react=[(0.9, "stars_w"), (3.6, "stars")], expr=[(0.9, "w", "wink"), (3.6, "m", "blush")]),
  dict(n="٤", bubble="تصبح على حضني", pre="ينام", hl="وهو يبتسم", react=[(1.3, "hearts")], expr=[(1.3, "m", "hearts"), (1.9, "w", "smile")]),
]
CTA = dict(l1="وهمسات أجرأ من كذا", l2="جمعتها لك في", l3="باقة «الهالة المسيطرة»", link="الرابط أعلى صفحتي", d=6.0)
