import json, re
C = {
1:("Read this twice. It's for you.","Send it to the woman who needs it today.","#selfworth #womenempowerment #youareenough #positivevibes #selflove"),
2:("Every daughter deserves to hear this.","Tag your daughter, or save it for the day she needs it.","#daughters #momlife #motherdaughter #raisinggirls #selfworth"),
3:("Waiting for him to change cost her more than the relationship.","Has this ever been you? Be honest in the comments.","#relationshiptruths #toxicrelationships #healingjourney #selfrespect #womenofinstagram"),
4:("Someday is not a day of the week.","Save this and do the thing you've been postponing.","#motivation #liveyourlife #mindsetshift #noregrets #dailyinspiration"),
5:("If this is your only wish for 2026, you're not alone.","Type 'rest' if you felt this in your chest.","#2026 #nervoussystemhealing #mentalhealth #healingjourney #selfcare"),
6:("'That's not independence. That's grief.'","Send this to the friend who always says 'I'll handle it.'","#hyperindependence #childhoodtrauma #healingjourney #therapy #mentalhealthawareness"),
7:("Her hair says what she won't.","Which one are you today? Tell me below.","#womensupportingwomen #mentalload #selfcare #womenofinstagram #relatable"),
8:("Remember this the next time you hear a rumor about her.","Agree? Drop a 💯.","#queenenergy #womenempowerment #confidence #highvaluewoman #selfrespect"),
9:("Send this to her. Right now.","Don't scroll past without sending it to one strong woman.","#strongwomen #womensupportingwomen #empoweredwomen #motivation #selfbelief"),
10:("For everyone who's tired but still showing up.","Comment 'keep going' if this found you at the right time.","#keepgoing #faith #motivation #trusttheprocess #dontgiveup"),
11:("For the mom who never hears it enough.","Send this to her. She'll know.","#momlife #momsofinstagram #motherhood #supermom #womensupportingwomen"),
12:("Dating is optional when peace is already home.","Would you agree? Yes or no below.","#singlelife #selfrespect #highstandards #peaceofmind #independentwoman"),
13:("Tag someone who's been fighting quietly.","Tell them you see them.","#warrior #strongwomen #resilience #proudofyou #motivation"),
14:("Happiness lives in the quiet things.","What's your favorite ordinary moment? Tell me.","#slowliving #gratitude #simplepleasures #mindfulness #peacefullife"),
15:("To the girl who makes the whole world lighter.","Tag your daughter.","#daughter #momlife #motherdaughter #girlmom #love"),
16:("To all the chill girls who hustle.","Send this to your hustle bestie.","#bossbabe #hustle #womeninbusiness #peaceofmind #thatgirl"),
17:("Behind that 'I don't care' is a story.","Girl, if this is you, my page is for you. Follow for more.","#healingjourney #breakuprecovery #selflove #rebuild #womenofinstagram"),
18:("Needing a man and choosing one are not the same thing.","Save this for the next time someone asks.","#independentwoman #highvaluewoman #selfrespect #relationshipgoals #knowyourworth"),
19:("Make your life the best story ever told.","Send this to the friend who needs a push.","#liveyourlife #yolo #motivation #adventure #noregrets"),
20:("Welcome to my unbothered era.","Comment 'unbothered' if you're here too.","#unbothered #peaceofmind #selflove #confidence #mindyourbusiness"),
21:("Let them. Just don't let them change who you are.","Tag a mom raising strong girls.","#letthemtheory #letthem #raisinggirls #girlmom #selfworth"),
22:("You were always more than enough.","Send this to your daughter, or to the little girl in you.","#daughter #youareenough #selflove #innerchild #momlove"),
23:("Things every woman should know.","Which one hit hardest? Tell me the number.","#datingadvice #relationshiptips #knowyourworth #redflags #highvaluewoman"),
24:("She doesn't fall easily. She rebuilds.","Send this to a woman who survived it all.","#resilience #strongwomen #survivor #womenempowerment #nevergiveup"),
25:("Dating in your 30s, explained.","Tag your single bestie 😂","#datinginyour30s #singlelife #datinghumor #relatable #funny"),
26:("Nobody talks about the Type C girl.","Type C girls, say hi 👋","#typecgirl #relatable #womenhumor #thatgirl #realtalk"),
27:("Nobody's talking about how impossible this schedule is.","Moms, does this sound like your week?","#workingmom #momlife #mentalload #momsofinstagram #realtalk"),
28:("What she's really afraid of.","Agree or disagree? Comments are open.","#womenempowerment #relationshiptruths #marriage #selfworth #realtalk"),
29:("Single isn't a curse. It's the luxury package.","Tag the single girl who's glowing.","#singlelife #singleandhappy #glowup #selflove #peaceofmind"),
30:("No off switch. Still doing it all.","Send this to a single mom you admire.","#singlemom #momlife #strongwomen #mentalload #momsofinstagram"),
31:("Real men know the difference.","Would you agree? Tell me below.","#femininenergy #divinefeminine #realmen #relationshipgoals #softlife"),
32:("Hard to deal with sometimes. Impossible to replace.","Is this you? Be honest.","#overthinker #relationshiptruths #sensitivesoul #lovelanguage #relatable"),
33:("A guide to women's emotional language.","Send this to someone who needs to read it.","#relationshiptips #emotionalintelligence #communication #lovelanguage #relationshipgoals"),
34:("When it's you, it's only you.","Comment 'loyal' if this is your rule.","#loyalty #relationshipgoals #love #realtalk #selfrespect"),
35:("A daughter's journey with her mother.","Tag your mom. Then call her.","#mom #motherdaughter #momlove #grateful #family"),
36:("He's out there. And he won't need space to decide.","Save this for the day you start doubting.","#rightperson #relationshipgoals #love #waiting #faith"),
37:("For anyone breaking quietly today.","You're not alone. Leave a 🤍 if this is you.","#mentalhealth #heartbreak #healing #youarenotalone #feelings"),
38:("A peaceful home starts with how she's treated.","Send this to someone who needs to hear it.","#marriage #respect #relationshiptruths #emotionallabor #womenempowerment"),
39:("Be the storm.","Tag a mom raising a fearless girl.","#raisinggirls #girlmom #strongwomen #fearless #knowyourworth"),
40:("A man in your house is not a man of the house.","Do you know the difference? Tell me.","#relationshipgoals #partnership #highstandards #independentwoman #selfrespect"),
41:("The downside and the upside of being my friend.","Tag the friend with zero filter 😂","#bestfriend #friendshipgoals #funny #relatable #besties"),
42:("Both things can be true.","Save this for the next time you're called 'dramatic.'","#accountability #selfrespect #boundaries #healing #realtalk"),
43:("Living alone isn't loneliness. It's freedom.","Who else loves their own company?","#livingalone #solitude #selflove #independentwoman #peaceofmind"),
44:("The best part of your book is still being written.","Send this to someone starting a new chapter.","#newchapter #lifelessons #motivation #healing #inspiration"),
45:("Being single isn't my fear. Settling is.","Comment 'settling is' if you agree.","#singlelife #selfrespect #highstandards #knowyourworth #nosituationships"),
46:("Bestie law. No questions asked.","Tag the bestie who'd fight with you.","#bestie #bestfriend #friendshipgoals #funny #ridewithme"),
47:("She's a lot. And she loves harder than anyone.","Tag him if he's lucky to have you.","#relationshipgoals #love #girlfriend #relatable #loyalty"),
48:("Butterflies or peace? Mom knew.","Save this for the day you meet him.","#relationshipadvice #healthylove #peace #momadvice #love"),
49:("Stop being easy. Let him pursue you.","Send this to the friend who does all the work.","#datingadvice #highvaluewoman #knowyourworth #selfrespect #standards"),
50:("The happiest men know this.","Tag your man 😂","#relationshipgoals #couplegoals #funny #girlfriend #love"),
51:("Everyone is borrowed.","Call someone you love today.","#borrowedpeople #lifelessons #presence #gratitude #love"),
}
COLD = {3,6,17,18,23,33,36,42,45,49}
ORDER = [45,23,6,18,29,3,12,33,9,28,17,25,36,8,5,40,32,49,21,38,14,34,1,42,26,24,31,20,2,37,43,16,11,19,48,27,13,44,47,10,22,4,50,39,15,30,35,41,7,51,46]
assert sorted(ORDER)==list(range(1,52))
plan = dict((int(k),v) for k,v in re.findall(r'(\d+):\["[bp]","([^"]+)"\]', open("render.js").read()))
q=[]
for i in ORDER:
    hook, ask, tags = C[i]
    title = plan[i].replace("_"," ")
    cap = f"{hook}\n\n{ask}\n\n"
    if i in COLD: cap += "Comment \"COLD\" and I'll send you my free guide: 5 calm replies for when he comes back.\n\n"
    cap += f"Music: \"{title}\" by Kevin MacLeod (incompetech.com), CC BY 4.0\n\n{tags}"
    assert "—" not in cap
    q.append({"id":f"tr{i:02d}","video_url":f"https://she-became-her-kit.vercel.app/m/tr{i:02d}.mp4","caption":cap,"status":"pending"})
json.dump(q, open("queue.json","w"), indent=1, ensure_ascii=False)
print(len(q))
