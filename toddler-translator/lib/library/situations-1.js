// Tantrums & Big Feelings / Hitting, Biting & Throwing
// Fields: id, cat, t (title), age [minMonths, maxMonths], q (how parents describe it),
// brain, now (first 30 seconds), say, avoid [[phrase, why]], after (prevent next time),
// p (principle ids), young (optional: adaptation for pre-verbal / under 2)

module.exports = [
  // ───────────── TANTRUMS ─────────────
  {
    id: "tantrum-no-reason", cat: "tantrums", t: "Meltdown over something tiny (wrong cup, broken cracker)", age: [15, 60],
    q: ["screaming because I gave him the wrong cup", "cracker broke and she lost it", "melts down over nothing", "freaks out over tiny things", "banana broke tantrum", "wrong color plate meltdown", "cries over little things all day"],
    brain: "To your toddler, the broken cracker isn't small — it's the loss of how things were supposed to be. Their brain is wired for predictability, and they don't yet have the skill to handle disappointment. Often the real cause is a full 'stress bucket' (tired, hungry, overstimulated) and the cracker was just the last drop.",
    now: ["Take one slow breath before you respond — your calm is the first tool.", "Get low, at eye level, and keep your voice soft and slow.", "Name the feeling in a few words. Don't fix the cracker yet.", "Stay close and quiet until the wave passes (usually 1–3 minutes)."],
    say: ["You wanted it the whole way. It broke. That's so disappointing.", "I'm right here. You can be sad.", "When you're ready, we can figure out what to do with the pieces."],
    avoid: [["\"It's just a cracker, stop it!\"", "Dismissing the feeling makes your child feel unseen and usually makes the crying louder and longer."], ["\"Fine, I'll get you a new one\" (to stop the crying)", "Rushing to fix teaches that screaming is how problems get solved."]],
    after: ["Check the HALT signals — tiny-thing meltdowns cluster before meals and naps.", "Offer a snack with protein before the usual 'witching hour'.", "Read a book about feelings and name emotions during calm moments."],
    p: ["downstairs", "name-tame", "hungry-tired", "regulate-self"],
    young: "Under 2: skip most words. Hold, rock or sway, and use a soothing 'shhh… you're sad'. Offer comfort with your body."
  },
  {
    id: "tantrum-told-no", cat: "tantrums", t: "Tantrum because you said \"No\"", age: [15, 60],
    q: ["screams when I say no", "tantrum when she doesn't get what she wants", "throws himself on the floor when I say no", "melts down when told no", "cant take no for an answer", "kicking and screaming because I said no"],
    brain: "Hearing 'no' collides with your toddler's strong drive for autonomy. They don't yet have the brain wiring to tolerate frustration, so the feeling explodes outward. The tantrum isn't manipulation — it's a nervous system overwhelmed by disappointment.",
    now: ["Decide: is your 'no' important? If yes, hold it — calmly, without re-arguing.", "Keep them safe (move hard objects away) and stay nearby.", "Acknowledge the wish, then stop talking. Fewer words work better.", "Wait it out. Don't give in when the screaming peaks."],
    say: ["You really, really wanted that. The answer is still no.", "It's okay to be mad. I'm staying right here.", "I wish I could say yes to everything. This one is a no."],
    avoid: [["\"If you don't stop, no park tomorrow!\"", "Threats in the middle of a meltdown add fear to an overwhelmed brain and rarely work."], ["Giving in after 5 minutes of screaming", "Intermittent giving-in is the strongest way to make tantrums happen more often."]],
    after: ["Say yes more often to things that don't matter so your 'no' means something.", "Replace 'no' with 'when/then' or 'later': 'Cookies are for after dinner.'", "Praise moments when they handle a small no: 'You were disappointed and you breathed. Wow.'"],
    p: ["sturdy", "dont-negotiate", "fantasy", "feelings-ok"],
    young: "Under 2: redirect quickly — distraction works well at this age. 'Not the remote. Here's your ball!'"
  },
  {
    id: "tantrum-long", cat: "tantrums", t: "Tantrums that last 20+ minutes", age: [18, 60],
    q: ["tantrum lasts forever", "screaming for 30 minutes", "she can't calm down", "tantrums last an hour", "won't stop crying no matter what", "meltdown that goes on and on"],
    brain: "Long tantrums often happen when the child is stuck in a fight-or-flight loop and too much input (talking, touching, offers, threats) keeps restarting the stress response. Sometimes the original trigger is long gone and the body just can't find the 'off switch' on its own yet.",
    now: ["Reduce input: lower lights, stop talking, put your phone away.", "Sit nearby on the floor. Be boring and calm — a lighthouse, not a lifeguard.", "Every few minutes, offer one short sentence of comfort.", "When the crying softens, offer a hug, water or a calm-down object."],
    say: ["I'm here. You're safe.", "You can have a hug when you're ready.", "Let's take a big breath together… like blowing a candle."],
    avoid: [["Constant questions: \"What's wrong? What do you want? Do you want juice?\"", "Too many words and choices overload an already flooded brain."], ["\"You're too old to act like a baby.\"", "Shame adds a second layer of distress and slows recovery."]],
    after: ["Track when long tantrums happen — fatigue is the #1 culprit.", "Create a 'calm corner' with a pillow, a soft toy and a feelings poster, and practice using it when calm.", "If tantrums regularly last more than 25 minutes, happen many times a day, or include self-injury, talk to your pediatrician."],
    p: ["downstairs", "safe-space", "low-words", "regulate-self"],
    young: "Under 2: try a change of scenery — carry them outside or to a dim room. Rhythmic movement (rocking, walking) helps the body settle."
  },
  {
    id: "tantrum-head-banging", cat: "tantrums", t: "Bangs head or hits self during a tantrum", age: [12, 48],
    q: ["bangs his head on the floor when mad", "hits herself when angry", "head banging tantrum", "scratches his own face when upset", "bites herself when frustrated", "throws head back on purpose"],
    brain: "Some toddlers release overwhelming frustration through their own body because they don't have words yet. It's common between 1 and 3 years and usually fades as language grows. Big reactions from adults can accidentally make it more frequent.",
    now: ["Calmly put something soft between their head and the floor (a pillow, your hand).", "Keep your face neutral and your voice low — don't panic.", "Gently hold their hands if they're hitting themselves and say what you're doing.", "Stay close until they settle."],
    say: ["I won't let you hurt your head. I'll keep you safe.", "You're so mad. You can stomp your feet or squeeze this pillow.", "I'm here. Mad is okay."],
    avoid: [["Big gasp, yelling or rushing in with lots of attention", "A dramatic reaction can make the behavior a powerful way to get your attention."], ["Ignoring it completely", "Safety comes first — protect calmly but without drama."]],
    after: ["Teach other 'big mad' outlets when calm: stomping, pushing a wall, squeezing a pillow.", "Build words: 'mad', 'help', 'stop' — or simple signs.", "Talk to your pediatrician if it causes injury, happens many times a day, happens when not upset, or there are concerns about speech or development."],
    p: ["i-wont-let", "attention", "feelings-ok", "practice"],
    young: "Under 2: protect, hold gently and rock. Teach the sign for 'help' and 'all done'."
  },
  {
    id: "tantrum-mad-at-mom", cat: "tantrums", t: "Screams at me to go away during a meltdown", age: [24, 60],
    q: ["screams go away mommy", "tells me to leave during tantrum", "doesn't want me to touch her when upset", "pushes me away when crying", "says I don't want you"],
    brain: "Some children feel more overwhelmed by touch and eye contact while upset. 'Go away' usually means 'This is too much right now' — not 'I don't love you'. They still need to know you're close and not leaving them alone with the feeling.",
    now: ["Respect the space: step back a few feet, but don't leave the room.", "Sit down and look slightly away so you seem less intense.", "Tell them you'll be right there.", "Offer to come closer every few minutes."],
    say: ["Okay, I'll give you space. I'm right here by the door.", "I'm not going anywhere. Call me when you want a hug.", "You don't want me close right now. That's okay."],
    avoid: [["\"Fine, I'm leaving then!\"", "Threatening to leave triggers fear of abandonment and escalates the meltdown."], ["Forcing a hug", "Touch while overwhelmed can feel like more pressure, not comfort."]],
    after: ["Later, ask: 'When you're really mad, what helps you — a hug or space?'", "Some kids are more sensitive to touch and sound; notice your child's pattern.", "Reconnect after with something warm and simple — a snack together, a book."],
    p: ["safe-space", "connect-redirect", "mgi"]
  },
  {
    id: "tantrum-frustration-task", cat: "tantrums", t: "Rage when something doesn't work (puzzle, shoes, tower)", age: [18, 60],
    q: ["gets so frustrated when he can't do something", "screams when the puzzle doesn't fit", "throws toys when tower falls", "angry when she can't put shoes on", "frustrated tantrum building blocks", "gives up and screams"],
    brain: "Your toddler wants to do it themselves, but their hands and planning skills are still catching up with their ideas. That gap between 'I want to' and 'I can't yet' is one of the most frustrating feelings of toddlerhood.",
    now: ["Wait a moment before helping — they might push through.", "Name the frustration so they feel understood.", "Offer the smallest possible help, not a takeover.", "Celebrate the effort, not just the result."],
    say: ["It won't go in! That's so frustrating.", "Do you want a little help or do you want to try again?", "You kept trying even when it was hard. That's how brains get stronger."],
    avoid: [["\"Here, let me do it.\" (taking it away)", "Taking over sends the message 'you can't' and removes the learning moment."], ["\"Why are you getting so upset? It's easy.\"", "It's not easy for them — dismissing makes them feel incompetent."]],
    after: ["Offer toys that are challenging but doable.", "Teach a 'help' word or sign and praise when they use it.", "Model your own frustration out loud: 'Oops, this lid is stuck. I'll take a breath and try again.'"],
    p: ["process-praise", "name-tame", "autonomy", "can-not-wont"]
  },
  {
    id: "tantrum-after-daycare", cat: "tantrums", t: "Falls apart as soon as I pick them up from daycare", age: [12, 60],
    q: ["meltdown after daycare pick up", "she's good at school but terrible at home", "falls apart when I pick him up", "after school restraint collapse", "angry after preschool", "behaves for teacher but not me"],
    brain: "This is often called 'after-school restraint collapse'. Your child spent the day holding it together around other people. When they see you — their safest person — they finally let go. It's a sign of trust, even though it doesn't feel that way.",
    now: ["Lower expectations for the first 20 minutes after pickup.", "Bring a snack and water — hunger is a big factor.", "Skip questions like 'How was your day?' for now.", "Offer closeness: a hug, a quiet car ride, calm music."],
    say: ["You worked hard all day. You're safe with me now.", "Let's have a snack and a cuddle first.", "I missed you!"],
    avoid: [["\"Why are you so good for your teacher and so bad for me?\"", "This turns their trust into shame."], ["Planning errands right after pickup", "A depleted child plus a store is a recipe for more meltdowns."]],
    after: ["Create a predictable 'landing routine' (snack → cuddle → free play).", "Save conversations about the day for bath or bedtime when they're relaxed.", "Make sure they're getting enough sleep — earlier bedtime helps a lot."],
    p: ["hungry-tired", "safe-space", "routine", "mgi"]
  },
  {
    id: "tantrum-overtired", cat: "tantrums", t: "Wild, crazy energy and meltdowns when overtired", age: [12, 60],
    q: ["hyper when tired", "crazy at night", "skipped nap and now melting down", "overtired and won't calm down", "running around wild before bed", "gets crazy in the evening"],
    brain: "When toddlers get overtired, their bodies release stress hormones that act like a second wind. It looks like energy, but it's actually exhaustion. Their tolerance for frustration drops to almost zero.",
    now: ["Recognize it's a sleep problem, not a behavior problem.", "Lower stimulation: dim lights, turn off TV, quiet voices.", "Move toward sleep sooner than usual.", "Use slow, heavy activities: a warm bath, a firm hug, slow rocking."],
    say: ["Your body is so tired. Let's help it slow down.", "Let's be sleepy turtles… slow, slow.", "Time for quiet. I'll stay with you."],
    avoid: [["Rough play or tickling to 'tire them out'", "It adds stimulation and makes falling asleep harder."], ["\"Stop being crazy!\"", "They can't — their body chemistry is in charge right now."]],
    after: ["Move bedtime 20–30 minutes earlier for a week.", "Protect naps — most toddlers need 11–14 hours total sleep (AAP).", "Keep a consistent bedtime routine every night."],
    p: ["hungry-tired", "routine", "regulate-self"]
  },
  {
    id: "tantrum-wants-mommy-only", cat: "tantrums", t: "Screams for Mommy and rejects Dad (or the other way)", age: [12, 60],
    q: ["only wants mommy", "screams when dad tries to help", "rejects her father", "only wants daddy not me", "parent preference crying", "won't let dad put him to bed"],
    brain: "Parent preference is a normal phase. Toddlers often attach strongly to one parent at a time, especially during growth spurts, new transitions or stress. It's not a sign of a weaker bond with the other parent.",
    now: ["The non-preferred parent stays calm and doesn't take it personally.", "The preferred parent briefly connects, then hands off warmly and confidently.", "Keep the routine with the other parent, while acknowledging the feeling.", "Avoid switching parents mid-routine after crying."],
    say: ["You wish Mommy was doing it. Tonight Daddy's doing bath. Mommy will come for a hug after.", "(Other parent) You can be sad. I'm going to take care of you.", "You love Mommy so much!"],
    avoid: [["The rejected parent saying \"Fine, I won't play with you then.\"", "It deepens the distance and makes the phase last longer."], ["Always giving in to the preferred parent", "This strengthens the pattern."]],
    after: ["Give the 'rejected' parent special one-on-one routines (Saturday pancakes, bath songs).", "The preferred parent can talk warmly about the other: 'Daddy makes the best fort.'", "Stay patient — most preference phases pass within weeks to months."],
    p: ["dont-negotiate", "special-time", "sturdy"]
  },
  {
    id: "tantrum-sad-crying", cat: "tantrums", t: "Inconsolable crying and sadness", age: [12, 60],
    q: ["crying and can't stop", "so sad and nothing helps", "sobbing for no reason", "crying a lot lately", "very sensitive cries easily", "cries at everything"],
    brain: "Crying is how the body releases stress. Sometimes children store up small frustrations and let them all out at once. Your job isn't to stop the tears but to be a calm, steady presence while they flow.",
    now: ["Check for physical causes: pain, illness, teething, hunger, fatigue.", "Hold them or sit close — offer comfort without rushing.", "Use a calm, slow voice.", "Let the cry finish naturally."],
    say: ["It's okay to cry. I've got you.", "Let it all out. I'm not going anywhere.", "You're having a really hard time. I'm here."],
    avoid: [["\"Stop crying or I'll give you something to cry about!\"", "This frightens your child and teaches them to hide feelings instead of handling them."], ["\"Big kids don't cry.\"", "Shame doesn't stop tears — it teaches children to bottle them up."]],
    after: ["Notice patterns: new changes (new sibling, move, daycare) often bring more tears.", "Give daily special time to fill their connection cup.", "If sadness continues for weeks, with low appetite, sleep changes or loss of interest in play, talk to your pediatrician."],
    p: ["safe-space", "feelings-ok", "hungry-tired", "special-time"]
  },
  {
    id: "tantrum-hates-changes", cat: "tantrums", t: "Melts down when plans change", age: [18, 60],
    q: ["upset when plans change", "melts down if we go a different way", "has to have things the same", "can't handle change in routine", "screams if we change the plan"],
    brain: "Predictability makes toddlers feel safe and in control. A sudden change removes that sense of control, and the brain reacts as if something is wrong. Some children are naturally more sensitive to change.",
    now: ["Pause and acknowledge how unexpected this feels.", "Explain the new plan simply and briefly.", "Offer something they CAN control (a choice within the new plan).", "Bring a familiar object or ritual if possible."],
    say: ["You thought we were going to the park. Now we have to go to the store. That's a surprise!", "Here's the new plan: store first, then home for a snack.", "Do you want to hold the list or push the cart?"],
    avoid: [["\"Stop overreacting, it's no big deal.\"", "For a change-sensitive child, it is a big deal. Dismissing it escalates fear."], ["Surprising them with changes without warning", "Last-minute surprises are much harder than previewed changes."]],
    after: ["Preview the day each morning: 'First breakfast, then Grandma's, then nap.'", "Use a simple picture schedule.", "Practice small changes on purpose in a playful way: 'Let's eat breakfast at the picnic table today!'"],
    p: ["prep", "routine", "choices", "warning"]
  },

  // ───────────── AGGRESSION ─────────────
  {
    id: "hits-parent", cat: "aggression", t: "Hits me when angry", age: [12, 60],
    q: ["he hits me when he's angry", "slaps me in the face", "hits mom when told no", "punches me when mad", "she smacked me", "hitting mommy", "toddler hitting parent", "hits me when I take something away", "hit me in the face when I turned it off", "hits me when I say no"],
    brain: "Hitting is an early, wordless way to say 'I'm so mad!' The part of the brain that stops an impulse before it becomes an action is still very immature. It's very common between 1 and 3 years and isn't a sign that your child will be violent.",
    now: ["Block or gently hold their hand — calmly, with a neutral face.", "Say the limit in a few firm, calm words.", "Name the feeling behind the hit.", "Show what they CAN do with the angry energy."],
    say: ["I won't let you hit me. I'm going to hold your hands.", "You're mad that the iPad is off. You can say 'I'm MAD!'", "You can stomp your feet or squeeze my hands hard."],
    avoid: [["Hitting back: \"See how it feels?\"", "This teaches that hitting is how big people solve problems. AAP advises against physical punishment."], ["Laughing or big dramatic reactions", "Big reactions can make hitting more interesting and more frequent."]],
    after: ["When everyone is calm, practice 'gentle hands' with a stuffed animal.", "Teach words like 'mad', 'stop' and 'mine'.", "Notice and praise gentle touches: 'You touched the baby so gently!'"],
    p: ["i-wont-let", "feelings-ok", "no-spank", "positive-opposite", "practice"],
    young: "Under 2: hold the hand gently, say 'Gentle', and show a gentle stroke. Repeat — it takes many repetitions."
  },
  {
    id: "hits-other-kids", cat: "aggression", t: "Hits or pushes other kids", age: [12, 60],
    q: ["hits other kids at the playground", "pushes kids at daycare", "hits his friend", "aggressive with other children", "shoved another child", "hit a kid at the park"],
    brain: "Toddlers often hit other children over toys, space or excitement because they can't yet stop, wait, or use words in the moment. Daycare reports of hitting are very common at this age.",
    now: ["Move in quickly and calmly. Stop the hit with your body.", "Check on the hurt child first (this also teaches empathy).", "State the limit to your child briefly.", "If needed, take a short break together away from the play."],
    say: ["I won't let you hit. Hitting hurts.", "You wanted the shovel. You can say 'My turn please'.", "Let's check on Mia. Is she okay? How can we help her feel better?"],
    avoid: [["Forcing an immediate \"Say sorry!\"", "A forced apology from an upset toddler teaches only the words. Model the repair instead."], ["Shaming in front of others: \"You're a bad boy!\"", "Labels like 'bad' become part of how a child sees themselves."]],
    after: ["Stay close during play with others and step in before the hit (watch for frustration signs).", "Role-play with toys: 'Teddy wants the truck. What can Teddy say?'", "Practice a 'my turn / your turn' game at home."],
    p: ["i-wont-let", "sportscast", "positive-opposite", "practice"]
  },
  {
    id: "biting", cat: "aggression", t: "Biting (me, siblings or other kids)", age: [10, 42],
    q: ["she bites other kids", "my toddler bit me", "biting at daycare", "bites when excited", "bites his brother", "toddler keeps biting"],
    brain: "Biting is very common between 1 and 3 years. Toddlers bite for many reasons: teething, exploring, excitement, frustration, or because they don't have words yet. AAP notes it usually fades as language develops.",
    now: ["Say 'No biting' in a calm, firm, low voice and move them away.", "Comfort the person who was bitten first.", "Show them what they can bite instead (a teether, crunchy food).", "Keep it brief — no long lecture."],
    say: ["Stop. I won't let you bite. Biting hurts.", "Teeth are for food. You can bite this teether.", "You were so excited! You can clap or squeeze your hands."],
    avoid: [["Biting back \"so they know how it feels\"", "This is confusing and hurtful, and teaches that biting is acceptable."], ["Long explanations right after the bite", "Big attention can reinforce the behavior."]],
    after: ["Watch for patterns: when, where, who, and what happened before (tired? crowded?).", "Keep teethers or crunchy snacks handy if teething.", "Teach words like 'Stop', 'Mine', 'Help'. Contact your pediatrician if biting is frequent after age 3."],
    p: ["i-wont-let", "attention", "hungry-tired", "positive-opposite"],
    young: "Under 18 months: biting is often exploration or teething. Calmly remove, offer a teether."
  },
  {
    id: "throws-things", cat: "aggression", t: "Throws toys, food or objects", age: [12, 60],
    q: ["throws toys when angry", "throws everything", "throwing things at me", "threw a toy at his sister", "keeps throwing stuff", "throws objects across the room"],
    brain: "Throwing is part of normal development (toddlers love to see cause and effect), but it can also be a way to release frustration. Either way, children need a clear, calm boundary and a safe alternative.",
    now: ["Calmly hold the hand or remove the object.", "State what can and can't be thrown.", "Offer a safe alternative to throw.", "If it continues, put the item away for now."],
    say: ["I won't let you throw blocks. Blocks are for building.", "You want to throw? Let's throw these soft balls in the basket!", "The truck needs a break. It's going on the shelf."],
    avoid: [["\"Do that one more time and you'll see!\"", "This invites testing and starts a power struggle."], ["Yelling every time", "Big reactions can make throwing a fun game."]],
    after: ["Create a 'throwing spot' with soft balls or bean bags.", "Practice throwing games outdoors to meet the need.", "Notice when they put toys down gently: 'You placed it so carefully!'"],
    p: ["i-wont-let", "positive-opposite", "natural-cons", "attention"]
  },
  {
    id: "kicking", cat: "aggression", t: "Kicks during diaper changes or getting dressed", age: [12, 48],
    q: ["kicks me during diaper change", "kicking when I change her", "kicks when getting dressed", "fights diaper changes", "won't lie down for diaper"],
    brain: "Lying on their back takes away a toddler's control and freedom to move — two things they care deeply about. Kicking is often a protest against being stopped mid-play, not an attempt to hurt you.",
    now: ["Pause and calmly hold their legs if needed for safety.", "Tell them what's happening and what you need.", "Offer a choice or a job.", "Try changing the diaper standing up."],
    say: ["I won't let you kick me. I'll hold your feet.", "Do you want to lie down or stand up for your diaper?", "Can you hold the clean diaper for me? You're my helper!"],
    avoid: [["Wrestling and holding them down roughly", "It increases fear and resistance next time."], ["\"Stop being so difficult!\"", "They're not trying to be difficult; they're trying to keep their autonomy."]],
    after: ["Give a warning before the change: 'Two more minutes, then diaper.'", "Keep a special toy only for diaper time.", "Sing a silly diaper song to make it a game."],
    p: ["choices", "autonomy", "warning", "playful"]
  },
  {
    id: "pulls-hair", cat: "aggression", t: "Pulls hair or scratches", age: [10, 48],
    q: ["pulls my hair", "scratches me", "pulling hair of other kids", "scratches her sister", "pulls baby's hair"],
    brain: "Hair pulling and scratching are common in young toddlers because they are exploring cause and effect and haven't learned how much force hurts. When older, it can also express frustration.",
    now: ["Gently but firmly unwrap their fingers.", "Say the limit calmly.", "Show a gentle touch instead.", "Keep nails short to reduce harm."],
    say: ["Ouch. I won't let you pull hair. That hurts.", "Gentle touches. Like this.", "You can squeeze this squishy ball instead."],
    avoid: [["Pulling their hair back", "Teaches that hurting is okay when you're upset."], ["Laughing (even if it's cute)", "Laughter makes it a game."]],
    after: ["Practice gentle touches on dolls and pets.", "Offer squishy toys or textured fabrics for tactile seekers.", "If a younger sibling is the target, supervise closely and step in early."],
    p: ["i-wont-let", "positive-opposite", "practice"]
  },
  {
    id: "hits-sibling-baby", cat: "aggression", t: "Hits or is rough with the baby", age: [18, 60],
    q: ["hits the new baby", "rough with baby brother", "pushed the baby", "tries to hurt the baby", "squeezes the baby too hard", "jealous and hits newborn"],
    brain: "A new baby is a huge change for a toddler. Feelings of jealousy, confusion and loss are normal. Toddlers can't yet manage these feelings, so they sometimes come out physically.",
    now: ["Calmly separate them — protect the baby without drama.", "Acknowledge your toddler's feelings.", "Stay connected to your toddler, not just the baby.", "Offer a safe way to show big feelings."],
    say: ["I won't let you hit the baby. I'll keep you both safe.", "Sometimes it's hard to have a baby here. You can tell me how you feel.", "You can show me your mad on the pillow."],
    avoid: [["\"You're a bad big brother!\"", "Shame increases jealousy and resentment toward the baby."], ["\"You have to love your sister!\"", "Feelings can't be ordered; acceptance helps them soften."]],
    after: ["Give your toddler 10 minutes of special time every day while someone else holds the baby.", "Read books about becoming a big sibling.", "Give them 'big kid' jobs that make them proud (fetch the diaper, sing to baby)."],
    p: ["i-wont-let", "feelings-ok", "special-time", "mgi"]
  },
  {
    id: "spits", cat: "aggression", t: "Spits at people", age: [18, 60],
    q: ["spits at me", "spitting when mad", "spits on people", "spits his food at me", "started spitting"],
    brain: "Spitting gets a huge reaction, which makes it powerful for a toddler who feels angry or wants attention. It's often a way to show strong feelings or test boundaries.",
    now: ["Keep your face calm and neutral — no big reaction.", "Briefly state the limit.", "Calmly move away or put food away if they spit food.", "Redirect to an acceptable way to use their mouth or show anger."],
    say: ["Spit goes in the sink.", "I won't let you spit at me. I'll move over here.", "You're angry. You can say 'I'm mad!' or blow raspberries on your arm."],
    avoid: [["Big reaction: \"Ew! That's disgusting! How dare you!\"", "Big reactions make spitting more rewarding."], ["Spitting back", "Models the behavior you want to stop."]],
    after: ["Play blowing games (bubbles, feathers, cotton balls) to meet the oral need.", "Praise calm words when they're mad.", "Be boring when it happens and very interested when they use words."],
    p: ["attention", "positive-opposite", "i-wont-let"]
  },
  {
    id: "hits-pet", cat: "aggression", t: "Hurts the dog or cat", age: [12, 60],
    q: ["hits the dog", "pulls the cat's tail", "rough with our pet", "chases the cat", "squeezes the puppy"],
    brain: "Toddlers don't yet understand that animals have feelings and can get hurt. They also can't predict an animal's reaction, which puts both the child and the pet at risk.",
    now: ["Calmly separate them right away — for both their safety.", "Explain briefly why.", "Show gentle petting together.", "Supervise every interaction."],
    say: ["I won't let you pull Max's tail. It hurts him.", "Let's pet him gently, like this — one finger.", "Max needs space now. Let's wave bye-bye."],
    avoid: [["Leaving a toddler alone with a pet", "Even friendly pets can bite when hurt or scared."], ["\"Bad girl!\"", "Labels don't teach — showing gentle touch does."]],
    after: ["Teach the 'one finger, gentle' rule.", "Give the pet a safe space the toddler can't reach.", "Read books about caring for animals."],
    p: ["i-wont-let", "positive-opposite", "practice"]
  },
  {
    id: "destructive", cat: "aggression", t: "Breaks or ruins things on purpose", age: [18, 60],
    q: ["broke his toy on purpose", "rips books", "ruins things when angry", "destroying stuff", "drew on the walls", "colors on furniture"],
    brain: "Toddlers are explorers who don't fully understand value or permanence. Sometimes destroying things is curiosity; sometimes it's anger. Either way, they need a calm limit and a chance to help fix it.",
    now: ["Calmly stop the action and remove the item.", "Name what happened without shaming.", "Offer a correct way to do the activity.", "Involve them in cleaning or repairing."],
    say: ["Walls are not for drawing. Paper is for drawing.", "The book got torn. Let's fix it together with tape.", "You're mad. You can tear this old newspaper."],
    avoid: [["\"You ruin everything!\"", "Big labels hurt self-esteem and don't teach anything."], ["Replacing broken things immediately", "Living with the natural consequence (the broken toy) teaches more."]],
    after: ["Put fragile and precious items out of reach.", "Create an 'OK to destroy' box (old magazines, boxes, play dough).", "Give art supplies a designated place and time."],
    p: ["natural-cons", "positive-opposite", "can-not-wont"]
  }
];
