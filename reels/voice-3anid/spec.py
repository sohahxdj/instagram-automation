# نوع ١٣ بصوت — voice-3anid
HOOK = dict(title='جُمل', sub='تخلي الرجّال العنيد', stamp='ينفّذ', line='ويحسب إنها فكرته', t_title=0.1, t_sub=0.5, shock=2.89, t_line=4.13, d=6.89)
T_ITEMS = [6.89, 13.64, 20.73, 26.22]
T_CTA = 31.45
ITEMS = [
  dict(n='١', bubble='وش رايك إنت؟ أنا أثق بقرارك', pre='ما يعاند', hl='اللي تستشيره', t_bubble=0.89, t_line=4.47, react=[(4.87, 'crown')], expr=[(4.87, 'm', 'smile')]),
  dict(n='٢', bubble='كنت بقترح شي.. بس يمكن عندك فكرة أحسن', pre='يكمّل فكرتك', hl='ويتبناها', t_bubble=1.01, t_line=4.34, react=[(4.74, 'stars')], expr=[(1.51, 'm', 'shock'), (4.74, 'm', 'blush')]),
  dict(n='٣', bubble='أدري إنك تعرف الصح', pre='يحس إنه لازم', hl='يثبتها', t_bubble=0.95, t_line=2.67, react=[(1.25, 'stars_w'), (2.97, 'haha')], expr=[(1.25, 'w', 'wink'), (2.97, 'm', 'laugh')]),
  dict(n='٤', bubble='ما راح أضغط عليك.. خذ وقتك', pre='يرجع لك', hl='موافق', t_bubble=0.88, t_line=3.14, react=[(3.44, 'hearts')], expr=[(3.44, 'm', 'hearts'), (3.94, 'w', 'blush')]),
]
CTA = dict(l1='وجُمل أقوى من كذا', l2='جمعتها لك في', l3='باقة «الهالة المسيطرة»', link='علّقي «سيطرة»', d=7.6)
