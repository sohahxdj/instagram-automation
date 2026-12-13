# نوع ١٣ بصوت — voice-khinaqa
HOOK = dict(title='خناقة؟', sub='جملة وحدة منك', stamp='يعتذر', line='هو.. مو إنتِ', t_title=0.1, t_sub=0.5, shock=1.79, t_line=2.56, d=4.27)
T_ITEMS = [4.27, 10.37, 16.23, 22.94]
T_CTA = 28.93
ITEMS = [
  dict(n='١', bubble='زعلانة منك.. بس ما أعرف أنام وإنت زعلان', pre='يذوب', hl='ويقرب', t_bubble=0.9, t_line=4.44, react=[(4.84, 'crown')], expr=[(4.84, 'm', 'smile')]),
  dict(n='٢', bubble='أنا ما أبي أكسب النقاش.. أبي أكسبك', pre='يحس', hl='إنه غلط', t_bubble=1.16, t_line=4.12, react=[(4.52, 'stars')], expr=[(1.66, 'm', 'shock'), (4.52, 'm', 'blush')]),
  dict(n='٣', bubble='نتكلم بكرة.. الحين بس ضمني', pre='توقفين الخناقة', hl='بدون تنازل', t_bubble=1.0, t_line=3.88, react=[(1.3, 'stars_w'), (4.18, 'haha')], expr=[(1.3, 'w', 'wink'), (4.18, 'm', 'laugh')]),
  dict(n='٤', bubble='أعرف إن قلبك طيب.. عشان كذا زعلت', pre='يعتذر', hl='قبل لا تكملين', t_bubble=0.93, t_line=4.04, react=[(4.34, 'hearts')], expr=[(4.34, 'm', 'hearts'), (4.84, 'w', 'blush')]),
]
CTA = dict(l1='وردود لكل خناقة', l2='جمعتها لك في', l3='باقة «الهالة المسيطرة»', link='علّقي «سيطرة»', d=5.87)
