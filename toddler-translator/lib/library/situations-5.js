// Separation & Fears / Sharing & Playdates / Whining, Rude Words & Lying

module.exports = [
  // ───────────── SEPARATION ─────────────
  {
    id: "sep-daycare-dropoff", cat: "separation", t: "Cries and clings at daycare drop-off", age: [10, 60],
    q: ["cries at daycare drop off", "screams when I leave her at preschool", "clings to me at daycare", "doesn't want me to leave", "separation anxiety at drop off"],
    brain: "Separation anxiety is a healthy sign of attachment. It peaks between 10 and 18 months and again around 2–3 years. Most children calm down within minutes after the parent leaves.",
    now: ["Create a short, predictable goodbye ritual.", "Say goodbye confidently — then leave.", "Hand them to a caregiver, not to an empty room.", "Don't sneak out."],
    say: ["I'll pick you up after nap time. Kiss, hug, high-five!", "You're sad I'm leaving. Ms. Sarah will take care of you. I always come back.", "I love you. See you after snack!"],
    avoid: [["Sneaking out while they're distracted", "Teaches them to stay on alert, increasing anxiety."], ["Long, drawn-out goodbyes", "Prolong the distress."]],
    after: ["Talk about the day positively.", "Read books about separation (e.g., 'The Kissing Hand').", "Ask the teacher how long the crying lasts."],
    p: ["connection-goodbye", "routine", "prep"]
  },
  {
    id: "sep-clingy", cat: "separation", t: "Super clingy — follows me everywhere", age: [12, 60],
    q: ["so clingy", "follows me everywhere", "won't let me go to the bathroom", "always wants to be held", "can't leave the room without crying"],
    brain: "Clinginess often increases during developmental leaps, illness, transitions (new sibling, new daycare) or when children sense your stress. They're checking that their safe base is still there.",
    now: ["Meet the need — offer closeness.", "Tell them where you're going and when you'll be back.", "Practice short separations.", "Stay calm and confident."],
    say: ["I'm going to the kitchen. I'll be right back.", "You want to be close to me. Let's cuddle first.", "I always come back."],
    avoid: [["\"Leave me alone!\"", "Increases the anxiety."], ["Pushing independence too fast", "Security leads to independence, not the other way around."]],
    after: ["Play peekaboo and hide-and-seek games.", "Give special time daily.", "Look at what might be stressing them."],
    p: ["safe-space", "special-time", "serve-return"]
  },
  {
    id: "sep-fear-dogs", cat: "separation", t: "Terrified of dogs, bugs or loud noises", age: [12, 60],
    q: ["scared of dogs", "afraid of loud noises", "terrified of the vacuum", "scared of bugs", "screams at the hand dryer", "afraid of fireworks"],
    brain: "Fears are normal at this age. Toddlers can't yet predict or control things like dogs or loud noises, which makes them feel unsafe.",
    now: ["Comfort first — take the fear seriously.", "Create distance from the fear.", "Narrate what's happening.", "Move slowly toward the fear later, at their pace."],
    say: ["The dog is big and you're scared. I'll hold you.", "The vacuum is loud! Let's cover your ears.", "We can watch the dog from far away."],
    avoid: [["Forcing them to touch the dog", "Increases the fear."], ["\"There's nothing to be scared of!\"", "Dismisses their real feeling."]],
    after: ["Read books about the feared thing.", "Use toys to play out the fear.", "Small, gradual exposures with lots of support."],
    p: ["safe-space", "feelings-ok", "prep"]
  },
  {
    id: "sep-doctor", cat: "separation", t: "Terrified of the doctor / shots", age: [12, 60],
    q: ["afraid of the doctor", "screams at the pediatrician", "scared of shots", "doctor visit meltdown", "terrified of vaccines"],
    brain: "Doctor visits involve strangers, being undressed, touched and sometimes pain. Fear makes sense. Preparation and honest support help a lot.",
    now: ["Prepare honestly ahead of time (don't promise 'no shots').", "Hold them in your lap during exams.", "Use distraction (songs, video, bubbles) during shots.", "Comfort and praise bravery afterward."],
    say: ["The doctor will check your ears and listen to your heart.", "The shot will pinch for a moment, then it's over. I'll hold you.", "You were brave even though you were scared!"],
    avoid: [["\"It won't hurt\" (when it will)", "Breaks trust."], ["Using the doctor as a threat", "Creates fear of medical care."]],
    after: ["Play doctor with a toy kit at home.", "Read books about doctor visits.", "Bring a comfort object."],
    p: ["prep", "practice", "process-praise"]
  },
  {
    id: "sep-bedtime-separation", cat: "separation", t: "Panics when I leave the room at bedtime", age: [12, 48],
    q: ["panics when I leave at bedtime", "screams when I close the door", "won't let me leave the room at night", "afraid to be alone at night"],
    brain: "Night separation is harder because darkness and being alone amplify fears. Children need to trust you'll return.",
    now: ["Use a check-in method: promise to come back and do it.", "Keep your goodbye ritual short and warm.", "Leave the door slightly open.", "Use a comfort object."],
    say: ["I'll come back to check on you in 3 minutes.", "Good night, sleep tight. I'm right outside.", "Here's my special kiss in your hand."],
    avoid: [["Leaving and not returning when promised", "Breaks trust and increases fear."], ["Staying until they're asleep every night (unless that's your choice)", "Creates dependence on your presence."]],
    after: ["Gradually extend the time between checks.", "Read 'The Kissing Hand' or similar.", "Make the room feel safe during the day."],
    p: ["connection-goodbye", "routine", "safe-space"]
  },

  // ───────────── SOCIAL ─────────────
  {
    id: "soc-wont-share", cat: "social", t: "Won't share toys", age: [15, 60],
    q: ["won't share", "doesn't want to share toys", "grabs toys back", "says mine mine mine", "refuses to share with friends"],
    brain: "True sharing requires empathy and impulse control that develop slowly — usually by age 3–4. Before that, 'mine' is normal and healthy.",
    now: ["Teach turn-taking instead of forced sharing.", "Use timers.", "Help them wait.", "Narrate feelings."],
    say: ["You're using the truck now. When you're done, it's Max's turn.", "Max is waiting. Let's set the timer.", "You gave Max a turn! He looks so happy."],
    avoid: [["\"Share right now or I'll take it away!\"", "Forced sharing teaches resentment, not generosity."], ["Taking the toy away from them to give it to another child", "Teaches that the bigger person can take things."]],
    after: ["Put away special toys before playdates.", "Model sharing yourself.", "Praise turn-taking."],
    p: ["sportscast", "positive-opposite", "can-not-wont"]
  },
  {
    id: "soc-grabs", cat: "social", t: "Grabs toys from other kids", age: [12, 60],
    q: ["grabs toys from other kids", "snatches toys", "takes toys from his friend", "grabbing at playgroup"],
    brain: "Toddlers act on impulse — they see something, they want it, they take it. The skill of asking and waiting is still being learned.",
    now: ["Calmly stop the grab.", "Return the toy to the first child.", "Teach the words.", "Help them wait."],
    say: ["Ava was using that. Let's give it back.", "You can say 'Can I have a turn?'", "Waiting is hard! Let's find something to do while you wait."],
    avoid: [["Shaming: \"You're so rude!\"", "Labels don't teach."], ["Letting it go every time", "Children need guidance to learn."]],
    after: ["Practice 'my turn' games at home.", "Stay close at playdates.", "Praise when they ask instead of grabbing."],
    p: ["sportscast", "positive-opposite", "practice"]
  },
  {
    id: "soc-playdate-meltdown", cat: "social", t: "Playdates always end in tears", age: [18, 60],
    q: ["playdates always end in tears", "fights with friends at playdates", "can't play nicely with other kids", "meltdown when friends come over"],
    brain: "Playdates involve sharing space, toys and attention — all hard for toddlers. Long playdates often exceed their social energy.",
    now: ["Keep playdates short (1 hour).", "Plan a structured activity.", "Step in early before conflict escalates.", "End on a positive note."],
    say: ["Let's do a craft together!", "You both want the blocks. Let's build a tower together.", "Time for snack! Everyone wash hands."],
    avoid: [["Long playdates when tired", "Overwhelming."], ["Expecting them to play without help", "Toddlers need support."]],
    after: ["Plan playdates after naps.", "Talk about the playdate beforehand.", "Put away special toys."],
    p: ["prep", "hungry-tired", "sportscast"]
  },
  {
    id: "soc-left-out", cat: "social", t: "Upset because another kid won't play with them", age: [30, 60],
    q: ["other kids won't play with him", "she says no one likes her", "excluded at the playground", "cries because friend won't play"],
    brain: "Being left out hurts at any age. Your child needs comfort and help to cope, not to be told it doesn't matter.",
    now: ["Listen and comfort.", "Acknowledge the feeling.", "Help them think of solutions.", "Avoid fixing everything."],
    say: ["That felt sad when Mia said no.", "What could you do now?", "Let's find someone else who wants to play."],
    avoid: [["\"Just ignore them!\"", "Dismisses the hurt."], ["Confronting the other child or parent immediately", "Children's social dynamics often change quickly."]],
    after: ["Role-play joining games.", "Arrange one-on-one playdates.", "Talk about friendship."],
    p: ["name-tame", "can-not-wont", "practice"]
  },

  // ───────────── WORDS ─────────────
  {
    id: "words-whining", cat: "words", t: "Constant whining", age: [24, 60],
    q: ["whines all day", "constant whining", "whiny voice", "whines for everything", "can't stand the whining"],
    brain: "Whining is often a sign of tiredness, hunger, boredom or a need for connection. It's a 'between' state: not quite crying, but not coping either.",
    now: ["Check basic needs.", "Respond calmly to the need.", "Teach a 'strong voice'.", "Don't give in to the whining itself."],
    say: ["I can't understand the whiny voice. Can you say it in your strong voice?", "You sound tired. Do you need a hug?", "Let's practice: 'Mommy, can I have water please?'"],
    avoid: [["Mocking the whining", "Hurtful and doesn't teach."], ["Giving in to stop the whining", "Teaches that whining works."]],
    after: ["Give connection before they need to whine for it.", "Practice 'strong voice' when calm.", "Praise asking nicely."],
    p: ["hungry-tired", "positive-opposite", "serve-return"]
  },
  {
    id: "words-i-hate-you", cat: "words", t: "Says \"I hate you!\" or \"You're mean!\"", age: [30, 60],
    q: ["says I hate you", "you're mean mommy", "you're not my friend", "says I don't love you", "told me she hates me"],
    brain: "'I hate you' means 'I'm SO angry and I don't have better words'. It's a sign they feel safe enough to express big feelings with you.",
    now: ["Stay calm — don't take it personally.", "Reflect the feeling behind the words.", "Hold the limit that caused the anger.", "Teach other words."],
    say: ["You're really mad at me. That's okay.", "You wish I would say yes. I hear you.", "You can say 'I'm SO mad at you!'"],
    avoid: [["\"That hurts my feelings! How could you say that?\"", "Makes them responsible for your feelings."], ["\"Go to your room!\"", "Punishes the expression of feelings."]],
    after: ["Teach feeling words.", "Read books about anger.", "Reconnect after the storm."],
    p: ["feelings-ok", "name-tame", "sturdy", "mgi"]
  },
  {
    id: "words-potty-talk", cat: "words", t: "Says 'poopy head' and bathroom words", age: [30, 60],
    q: ["says poopy head", "potty talk", "says bad words", "says butt and laughs", "bathroom language"],
    brain: "Potty words are thrilling to preschoolers because they get big reactions. It's a normal phase of testing language and humor.",
    now: ["Stay neutral and bored.", "Give a time and place for silly words.", "Redirect.", "Don't overreact."],
    say: ["Potty words are for the bathroom.", "Let's use silly words like 'banana-pants!'", "(Calmly) That word is for the bathroom."],
    avoid: [["Laughing", "Encourages it."], ["Big shock or punishment", "Makes the words more powerful."]],
    after: ["Create a 'silly words' time.", "Model kind language.", "Praise kind words."],
    p: ["attention", "positive-opposite", "playful"]
  },
  {
    id: "words-swears", cat: "words", t: "Repeated a swear word", age: [24, 60],
    q: ["said a swear word", "said the f word", "cursing", "repeated a bad word", "said shit"],
    brain: "Toddlers repeat words with emotional energy behind them. They usually don't know the meaning — they just noticed it's powerful.",
    now: ["Stay calm and neutral.", "Briefly say it's not a word we use.", "Offer a replacement word.", "Move on."],
    say: ["That's not a word we use. You can say 'Oh fiddlesticks!'", "That word makes people feel bad.", "Let's find a fun word for when you're mad."],
    avoid: [["Big reaction (laughing or shock)", "Makes it a fun game."], ["Punishing harshly", "Gives the word more power."]],
    after: ["Model the language you want.", "Pick fun 'frustration words' as a family.", "Watch what media they're exposed to."],
    p: ["attention", "positive-opposite"]
  },
  {
    id: "words-lying", cat: "words", t: "Lies (\"I didn't do it!\")", age: [30, 60],
    q: ["lies about everything", "says I didn't do it", "lying toddler", "blames her brother", "tells lies"],
    brain: "Early lying is a sign of cognitive development — they've realized you don't know everything they know. It's often driven by wanting to avoid trouble or wishful thinking.",
    now: ["Avoid asking questions you know the answer to.", "State what happened calmly.", "Focus on fixing, not confession.", "Make honesty safe."],
    say: ["I see milk on the floor. Let's get a towel.", "I wish it didn't happen too. Let's clean it up together.", "Thank you for telling me the truth. That's brave."],
    avoid: [["\"Did you do this?\"", "Sets them up to lie."], ["Harsh punishment for mistakes", "Makes lying more likely."]],
    after: ["Praise honesty.", "Read books about honesty.", "Model telling the truth."],
    p: ["mgi", "positive-opposite", "natural-cons"]
  }
];
