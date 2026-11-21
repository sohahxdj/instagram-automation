// Sleep & Bedtime / Eating & Mealtimes

module.exports = [
  // ───────────── SLEEP ─────────────
  {
    id: "sleep-stalling", cat: "sleep", t: "Stalls bedtime (one more book, water, potty…)", age: [24, 60],
    q: ["keeps asking for water at bedtime", "one more book every night", "stalls bedtime for an hour", "bedtime takes forever", "keeps coming up with excuses at bedtime", "needs to pee again at bedtime"],
    brain: "Bedtime means separation from you and the end of the fun. Stalling is a smart toddler strategy to keep connection going. They're not trying to manipulate you — they just want more of you.",
    now: ["Build the requests into the routine BEFORE lights out (water, potty, 2 books, hug).", "Stay calm and kind — and repeat the same short sentence.", "Use a visual bedtime chart so 'the chart' decides, not you.", "End with a predictable goodnight ritual."],
    say: ["Water was already in the routine. It's sleep time now.", "I love you. It's time to rest. I'll see you in the morning.", "You want more time with me. Tomorrow we'll read your favorite book first."],
    avoid: [["Negotiating each request differently every night", "Inconsistent answers teach that stalling works."], ["Getting angry: \"Go to bed NOW!\"", "Anger raises stress hormones that make falling asleep harder."]],
    after: ["Create a picture-based bedtime routine (bath, pajamas, teeth, potty, books, song).", "Try a 'bedtime pass' (1 card = 1 extra request).", "Give 10 minutes of connected special time earlier in the evening."],
    p: ["routine", "dont-negotiate", "special-time"]
  },
  {
    id: "sleep-gets-out", cat: "sleep", t: "Keeps getting out of bed", age: [24, 60],
    q: ["keeps getting out of bed", "won't stay in bed", "comes out of room every five minutes", "toddler bed won't stay", "climbs out of crib", "keeps coming out at night"],
    brain: "Once toddlers move to a big bed, the freedom is exciting. Getting out often becomes a game of seeing what you'll do. They need calm, boring, consistent returns to learn that bedtime is predictable.",
    now: ["Walk them back calmly with very few words.", "Keep lights dim and voice flat — no fun, no anger.", "Repeat the same short line every time.", "Expect 2–3 rough nights before it improves."],
    say: ["It's sleep time. Back to bed.", "I'll check on you in 5 minutes.", "(Each return, quietly) Bed."],
    avoid: [["Long conversations at the door", "Interaction rewards getting up."], ["Lying with them every night if you don't want this long-term", "It works short term but becomes a hard-to-break sleep association."]],
    after: ["Use a 'check-in' method: promise to come back and actually return (start every 2–3 minutes, then lengthen).", "Try a toddler sleep clock (stay in bed until the light turns green).", "Praise success in the morning: 'You stayed in your bed! Let's tell Daddy!'"],
    p: ["dont-negotiate", "attention", "routine"]
  },
  {
    id: "sleep-night-waking", cat: "sleep", t: "Wakes up at night and wants me", age: [12, 60],
    q: ["wakes up every night", "comes to our bed at night", "wakes at 2am crying", "night wakings", "won't sleep through the night", "screams at night for mommy"],
    brain: "All children wake briefly between sleep cycles. If they fell asleep with something (you, a bottle, rocking), they often need it again to fall back asleep. New skills, teething, illness or changes can also increase night waking.",
    now: ["Respond calmly and keep the room dark and quiet.", "Keep interaction short and boring.", "Comfort with touch and a few words, then help them settle in their own bed.", "Check for illness, teething or a wet diaper."],
    say: ["You're safe. It's still night time. Time to sleep.", "I'm here. Close your eyes.", "Mommy is close. See you in the morning."],
    avoid: [["Turning on bright lights or screens", "Light signals 'wake up' to the brain."], ["Inconsistent responses (sometimes bring to your bed, sometimes not)", "Unpredictability tends to increase night waking."]],
    after: ["Help them practice falling asleep independently at the start of the night.", "Use a comfort object (lovey) for children over 12 months.", "If waking includes snoring, gasping, or loud breathing, talk to your pediatrician."],
    p: ["routine", "regulate-self", "readiness"]
  },
  {
    id: "sleep-fear-dark", cat: "sleep", t: "Afraid of the dark or monsters", age: [30, 60],
    q: ["scared of the dark", "afraid of monsters under the bed", "scared to sleep alone", "says there's a monster", "afraid of shadows at night", "nightmares"],
    brain: "Around ages 2–5, imagination grows faster than the ability to tell fantasy from reality. Fears of the dark and monsters are a normal developmental stage, not a sign that something is wrong.",
    now: ["Take the fear seriously, even if it seems silly.", "Comfort calmly and confidently.", "Give them a tool that makes them feel brave.", "Keep the goodbye short and warm."],
    say: ["You feel scared. I'm here and you're safe.", "Monsters are pretend. Our house is safe.", "Let's give Bunny a special job — he's the night guard!"],
    avoid: [["\"Don't be silly, there are no monsters!\"", "Dismissing the fear doesn't make it go away; it makes them feel alone with it."], ["Spraying 'monster spray' every night for months", "Too much 'monster removal' can confirm monsters are real. Use lightly and mix with reassurance."]],
    after: ["Use a dim night light (warm color).", "Read books about the dark during the day.", "Avoid scary shows or videos, especially in the evening."],
    p: ["safe-space", "playful", "feelings-ok"]
  },
  {
    id: "sleep-nap-refusal", cat: "sleep", t: "Refuses to nap", age: [12, 60],
    q: ["won't nap", "refuses naps", "fights nap time", "dropping nap", "screams at nap time", "won't sleep in the afternoon"],
    brain: "Many toddlers resist naps because they don't want to miss anything. Between ages 3 and 5 many children naturally drop their nap. Watch for signs: are they cheerful in the evening without it?",
    now: ["Keep the pre-nap routine short and consistent.", "Call it 'rest time' if they resist the word 'nap'.", "Offer quiet books or soft toys in bed.", "Stay calm — you can't force sleep, but you can require rest."],
    say: ["You don't have to sleep. Your body just needs to rest.", "Rest time is quiet time in your bed.", "I'll come get you when the timer rings."],
    avoid: [["Battling for an hour", "Stress makes sleep harder. Shift to 'quiet time' instead."], ["Letting them skip and then a 5pm car nap", "Late naps push bedtime and cause night problems."]],
    after: ["If they skip naps, move bedtime 30–60 minutes earlier.", "Watch total sleep (most 1–2 year olds need 11–14 hours; 3–5 year olds 10–13 hours — AAP).", "Keep rest time daily even if they don't sleep."],
    p: ["routine", "readiness", "hungry-tired"]
  },
  {
    id: "sleep-wont-sleep-alone", cat: "sleep", t: "Won't fall asleep unless I'm in the room", age: [12, 60],
    q: ["won't fall asleep without me", "needs me to lie with him", "only sleeps if I hold her", "I have to stay until he sleeps", "cries if I leave the room at bedtime"],
    brain: "Falling asleep is a skill that's learned gradually. If they always fall asleep with you, being alone feels strange and scary. A gradual approach helps them build the skill without panic.",
    now: ["Choose a plan you can stick to for 2 weeks.", "Try a gradual retreat: chair next to bed → middle of room → door.", "Keep your presence boring (no talking, no phone light).", "Praise successes in the morning."],
    say: ["I'll sit in my chair while you rest.", "You're learning to fall asleep by yourself. You can do it.", "I'll check on you in a few minutes."],
    avoid: [["Sneaking out once they're asleep", "Waking up and finding you gone can increase anxiety."], ["Switching methods every few nights", "Consistency is what makes it work."]],
    after: ["Move your chair a little farther every 3–4 nights.", "Use a comfort object and a predictable goodnight phrase.", "Make the bedroom a happy place during the day too."],
    p: ["routine", "readiness", "connection-goodbye"]
  },
  {
    id: "sleep-early-waking", cat: "sleep", t: "Wakes up super early (5am)", age: [12, 60],
    q: ["wakes up at 5am", "up too early every morning", "early riser", "won't sleep past 5", "wakes up before sunrise"],
    brain: "Early waking is often caused by light, noise, being overtired, or a bedtime that's too late — counterintuitively, a later bedtime often leads to EARLIER waking.",
    now: ["Keep the room dark (blackout curtains).", "Treat waking before 6am like night time: dim, quiet, boring.", "Use a toddler sleep clock for kids over 2.", "Don't start the day with screens or big excitement."],
    say: ["It's still sleepy time. The clock isn't green yet.", "You can rest quietly with Bunny until the light turns green.", "Good morning! You waited for the green light!"],
    avoid: [["Moving bedtime later to make them sleep later", "Overtiredness often causes earlier waking."], ["Immediately giving a tablet at 5am", "Rewards early waking."]],
    after: ["Try moving bedtime EARLIER by 15–30 minutes.", "Check naps aren't too long or too late.", "Use white noise to block early morning sounds."],
    p: ["routine", "hungry-tired"]
  },
  {
    id: "sleep-bedtime-battle", cat: "sleep", t: "Huge fight every night at bedtime", age: [18, 60],
    q: ["bedtime is a battle", "screams at bedtime", "fights going to bed every night", "won't put pajamas on at bedtime", "bedtime meltdown every night"],
    brain: "When bedtime has become a battle, both parent and child arrive stressed. The child's nervous system is on alert, which makes sleep even harder. Repairing the routine and the mood is the key.",
    now: ["Start the routine 15 minutes earlier so you're not rushed.", "Make it playful: race to pajamas, silly songs.", "Give choices at each step.", "Keep the last 20 minutes calm and screen-free."],
    say: ["Do you want the dinosaur or the star pajamas?", "Bunny is SO sleepy. Can you help put him to bed?", "First teeth, then two books."],
    avoid: [["Threats: \"If you don't go to bed now, no park tomorrow!\"", "Fear and anger increase stress hormones that block sleep."], ["Screens right before bed", "Blue light and excitement make falling asleep harder (AAP)."]],
    after: ["Make a picture bedtime chart they can follow and check.", "Same order, same time, every night — research shows routines improve toddler sleep (Mindell et al.).", "Add a connection moment: '3 good things about today'."],
    p: ["routine", "choices", "playful", "screens-aap"]
  },

  // ───────────── EATING ─────────────
  {
    id: "eat-picky", cat: "eating", t: "Picky eater — won't eat anything but a few foods", age: [12, 60],
    q: ["picky eater", "only eats chicken nuggets", "refuses vegetables", "won't try new foods", "only eats pasta", "won't eat anything I cook"],
    brain: "Picky eating peaks between ages 2 and 6. It's partly protective (a natural wariness of new foods) and partly about control. Children may need to see a new food 10–15 times before they accept it.",
    now: ["Serve one 'safe' food at every meal alongside new foods.", "Put small portions of new foods on the plate — no pressure.", "Eat the food yourself and enjoy it.", "Let them decide whether and how much to eat."],
    say: ["You don't have to eat it. It can just sit on your plate.", "This is a carrot. It's crunchy! Want to touch it or smell it?", "You can have more pasta, and there's broccoli too."],
    avoid: [["\"Just one more bite!\"", "Pressure to eat increases resistance and makes kids eat less (Satter)."], ["Making separate meals every time", "It narrows their food world even more."]],
    after: ["Involve them in shopping and cooking.", "Use 'food play' (smelling, touching, licking).", "If your child eats fewer than 15–20 foods, is losing weight, or gags a lot, ask your pediatrician."],
    p: ["doi-feeding", "autonomy", "positive-opposite"]
  },
  {
    id: "eat-refuses-dinner", cat: "eating", t: "Refuses dinner, then wants snacks later", age: [18, 60],
    q: ["won't eat dinner then hungry later", "refuses dinner asks for snacks", "says not hungry at dinner", "only wants snacks", "skips meals then wants food at bedtime"],
    brain: "Toddlers have small stomachs and appetites that vary from day to day. If they snack a lot or drink lots of milk or juice, they may truly not be hungry at dinner.",
    now: ["Stay neutral — no pressure, no bribes.", "Let them leave the table if they're not hungry.", "Explain calmly when the next eating time is.", "Offer the same food (or a planned snack) at the next eating time."],
    say: ["Your body isn't hungry. That's okay. Kitchen closes after dinner until snack time.", "Snack time is after bath. We'll have fruit then.", "You can listen to your tummy."],
    avoid: [["\"You can have dessert if you eat your vegetables.\"", "It makes vegetables look like a punishment and dessert like a prize."], ["Giving any snack they want 30 minutes after dinner", "It teaches that skipping dinner leads to snacks."]],
    after: ["Have a structured schedule: 3 meals + 2–3 snacks, about 2–3 hours apart.", "Limit milk (2–3 cups/day) and juice between meals.", "Keep the mood at the table pleasant, not a battle."],
    p: ["doi-feeding", "routine", "dont-negotiate"]
  },
  {
    id: "eat-throws-food", cat: "eating", t: "Throws food on the floor", age: [10, 48],
    q: ["throws food on the floor", "drops food from the high chair", "throws his plate", "food on the floor every meal", "throws food when done"],
    brain: "Throwing food is often a toddler's way of saying 'I'm done', exploring gravity, or seeing your reaction. It's usually not defiance.",
    now: ["Calmly state the rule.", "Teach a 'done' word or sign.", "If they throw again, end the meal calmly.", "Avoid big reactions."],
    say: ["Food stays on the table. If you're done, say 'All done'.", "Looks like you're all done. Let's wash hands.", "You can put food you don't want in this bowl."],
    avoid: [["Laughing or yelling", "Both turn throwing into a fun game."], ["Giving back lots of food after throwing", "Teaches that throwing has no consequence."]],
    after: ["Put a 'no thank you' bowl on the table.", "Give small portions so there's less to throw.", "Teach the 'all done' sign — praise when used."],
    p: ["natural-cons", "positive-opposite", "attention"],
    young: "Under 18 months: most food throwing is play and exploration. Small portions and the 'all done' sign help."
  },
  {
    id: "eat-wont-sit", cat: "eating", t: "Won't sit at the table during meals", age: [15, 60],
    q: ["won't sit at the table", "gets up during dinner", "runs around while eating", "won't stay in high chair", "eats while walking around"],
    brain: "Toddlers have short attention spans (a few minutes) and lots of energy. Long meals are hard for their bodies. Expecting 10–15 minutes is realistic for most 2–3 year olds.",
    now: ["Keep meals short and pleasant.", "Make sure feet are supported (a footrest helps them sit still).", "Let them know when getting up means 'done'.", "Bring them into conversation at the table."],
    say: ["We sit to eat. If you get up, it means you're done.", "Let's sit together. Tell me about your day!", "When you're full, you can say 'May I get down?'"],
    avoid: [["Following them around with a spoon", "Teaches that eating happens anywhere, and leads to grazing."], ["Long table rules lectures", "Toddlers learn from consistent action, not lectures."]],
    after: ["Eat as a family when possible — modeling matters.", "Keep toys and screens away from the table.", "Gradually extend sitting time with fun table conversation."],
    p: ["routine", "natural-cons", "doi-feeding"]
  },
  {
    id: "eat-only-sweets", cat: "eating", t: "Begs for sweets/candy all the time", age: [18, 60],
    q: ["only wants candy", "asks for sweets all day", "screams for cookies", "obsessed with sugar", "wants dessert every time", "tantrum for chocolate"],
    brain: "Humans are born preferring sweet tastes. When sweets are rare and forbidden, they become even more exciting. A relaxed, predictable approach reduces the obsession.",
    now: ["Acknowledge the wish without giving in.", "Tell them when sweets are part of the plan.", "Don't use sweets as rewards or bribes.", "Offer the planned meal or snack."],
    say: ["You love cookies! Cookies are for Saturday treat day.", "I know you want candy. We're having apples now.", "Dessert comes with dinner sometimes — tonight is not a dessert night."],
    avoid: [["Using candy to stop a tantrum", "It teaches that tantrums earn sweets."], ["Calling foods 'bad' or 'junk'", "Labels can make them more desirable and create guilt."]],
    after: ["Make sweets predictable (e.g., small dessert with dinner sometimes) so they're not forbidden fruit (Satter).", "Keep sweets out of sight at home.", "Offer naturally sweet foods (fruit, yogurt) at snacks."],
    p: ["doi-feeding", "dont-negotiate", "fantasy"]
  },
  {
    id: "eat-wants-bottle", cat: "eating", t: "Still wants a bottle or too much milk", age: [12, 48],
    q: ["won't give up bottle", "drinks too much milk", "wants bottle all day", "still uses bottle at 2", "only wants milk not food"],
    brain: "Bottles are about comfort as much as food. Too much milk (over 2–3 cups/day after age 1) can fill tiny stomachs and reduce appetite for other foods, and can affect iron levels (AAP).",
    now: ["Offer milk in an open cup or straw cup at meals.", "Offer comfort in other ways (cuddles, a lovey).", "Replace one bottle at a time.", "Stay calm — this is a gradual process."],
    say: ["Milk comes in your big kid cup now.", "You want something cozy. Let's cuddle with Teddy.", "Bottles are going to the babies who need them."],
    avoid: [["Bottle in bed", "Can harm teeth and creates a sleep association."], ["Going cold turkey during big changes (new sibling, move)", "Adds stress at a hard time."]],
    after: ["AAP recommends weaning from bottles between 12 and 24 months.", "Remove the bottle you'd miss least first (often midday).", "Talk to your pediatrician about milk amounts and iron."],
    p: ["readiness", "doi-feeding", "routine"]
  },
  {
    id: "eat-gagging-vomit", cat: "eating", t: "Gags or spits out new textures", age: [10, 48],
    q: ["gags on food", "spits out lumpy food", "gags on new textures", "throws up when eating new food", "won't eat chunks"],
    brain: "Gagging on new textures is common in young toddlers who are still learning to chew. A sensitive gag reflex can also make some children cautious about new foods.",
    now: ["Stay calm — your face tells them if they're okay.", "Let them spit the food out without fuss.", "Offer smaller pieces and softer textures.", "Never force food."],
    say: ["That felt funny in your mouth. You can spit it in the bowl.", "Let's try a tiny piece. You're the boss of your mouth.", "Chew, chew, chew like a dinosaur!"],
    avoid: [["Panicking or showing disgust", "Fear around food makes eating harder."], ["Forcing them to swallow", "Increases fear and gagging."]],
    after: ["Progress textures slowly (smooth → mashed → soft pieces).", "Model chewing in a fun way.", "If your child chokes (silent, can't breathe) — call emergency services immediately. If gagging is frequent or they struggle with all textures after 18 months, ask your pediatrician."],
    p: ["doi-feeding", "autonomy", "regulate-self"]
  }
];
