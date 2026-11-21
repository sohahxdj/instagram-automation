// Leaving & Transitions / Screens & Devices / Siblings & New Baby

module.exports = [
  // ───────────── TRANSITIONS ─────────────
  {
    id: "trans-leave-park", cat: "transitions", t: "Won't leave the park / playground", age: [15, 60],
    q: ["won't leave the park", "screams when we leave the playground", "runs away when it's time to go", "tantrum leaving the park", "refuses to leave", "doesn't want to go home"],
    brain: "Leaving a fun place requires your child to stop something enjoyable and switch attention — two skills (impulse control and flexible thinking) that are still under construction. It's genuinely hard for their brain.",
    now: ["Give warnings: '5 more minutes', then '2 more slides'.", "Offer a goodbye ritual (wave bye to the swings).", "Give a choice about HOW to leave.", "If they resist, calmly carry them while acknowledging feelings."],
    say: ["Two more slides, then we say bye-bye to the park.", "Do you want to hop like a bunny or tiptoe like a mouse to the car?", "You wish we could stay forever! We'll come back soon."],
    avoid: [["\"Okay, I'm leaving without you! Bye!\"", "Threats of abandonment cause fear and damage trust."], ["Giving 10 'last chances'", "It turns leaving into a negotiation and makes the next time harder."]],
    after: ["Make leaving predictable: same countdown, same ritual every time.", "Talk about the plan before you go: 'We play, then we go home for lunch.'", "Plan something to look forward to after the park."],
    p: ["warning", "choices", "fantasy", "sturdy"]
  },
  {
    id: "trans-car-seat", cat: "transitions", t: "Fights the car seat", age: [12, 48],
    q: ["fights car seat", "arches back in car seat", "screams in car seat", "won't get in the car seat", "refuses to buckle"],
    brain: "Being strapped in takes away freedom and control. Car seat resistance is very common in toddlers who are discovering their independence.",
    now: ["Calmly state that the car seat is not optional — safety is non-negotiable.", "Give them a job (climb in by themselves, push the button).", "Make it playful: count clicks, sing a buckle song.", "If needed, gently but firmly place and buckle them, narrating as you go."],
    say: ["Car seat keeps you safe. It's not a choice.", "Do you want to climb in yourself or should I lift you?", "Click! Click! Let's see if the seat can hug you tight!"],
    avoid: [["Driving without being buckled (even a short trip)", "Safety can't be negotiated."], ["Long arguments in the parking lot", "The more words, the bigger the battle."]],
    after: ["Keep a special 'car only' toy or book.", "Check that straps aren't too tight or that they aren't too hot.", "Practice buckling stuffed animals at home."],
    p: ["sturdy", "choices", "autonomy", "playful"]
  },
  {
    id: "trans-stop-playing", cat: "transitions", t: "Won't stop playing to come eat / bath / leave", age: [18, 60],
    q: ["won't stop playing", "ignores me when it's time for dinner", "won't come to the table", "doesn't want to stop playing", "refuses to come for bath"],
    brain: "When toddlers are deeply engaged in play, switching to something else is hard for their developing brains. Ending play feels like losing something important.",
    now: ["Get close and connect with their play first.", "Give a clear warning and a timer.", "Help their play 'pause' instead of 'end'.", "Follow through calmly when the time is up."],
    say: ["Wow, you built a big tower! In 2 minutes, it's dinner time.", "Let's put a 'save' sign on your tower so it waits for you.", "The timer rang. Let's say 'See you later, blocks!'"],
    avoid: [["Shouting from another room", "Toddlers often don't register instructions from far away."], ["Suddenly switching off their activity", "Abrupt endings cause bigger reactions."]],
    after: ["Use a visual timer.", "Keep transitions consistent and predictable.", "Use 'when/then': 'When we finish dinner, then you can play more.'"],
    p: ["warning", "connect-redirect", "when-then"]
  },
  {
    id: "trans-morning-rush", cat: "transitions", t: "Mornings are chaos — we're always late", age: [18, 60],
    q: ["mornings are a nightmare", "always late because of my toddler", "won't get ready in the morning", "morning routine battle", "dawdling in the morning"],
    brain: "Toddlers don't have a sense of time or urgency yet. Rushing raises everyone's stress, which makes toddlers resist even more.",
    now: ["Slow your own body and voice down — rushing makes it slower.", "Use a picture chart for the morning steps.", "Turn tasks into games and races.", "Focus on one step at a time."],
    say: ["What's next on our chart?", "Can you get your shoes on before I count to 10?", "First shoes, then you can pick the song in the car."],
    avoid: [["\"Hurry up! We're late!\" (on repeat)", "It adds stress and doesn't speed them up."], ["Doing 5 instructions at once", "Toddlers can process one step at a time."]],
    after: ["Prepare the night before (clothes, bags, lunches).", "Wake up 15 minutes earlier for a calmer start.", "Add 5 minutes of connection first thing — it often speeds up the rest."],
    p: ["routine", "playful", "regulate-self", "when-then"]
  },
  {
    id: "trans-leaving-house", cat: "transitions", t: "Won't put shoes on / won't leave the house", age: [18, 60],
    q: ["won't put shoes on", "refuses to leave the house", "takes forever to put on jacket", "won't wear coat", "fights putting on shoes"],
    brain: "Getting dressed to go out is a series of small transitions, and each one is a chance to say 'no' and practice autonomy. They're asserting control, not trying to make you late.",
    now: ["Give a choice within the task.", "Let them do as much as possible themselves.", "Make it a game or a race against a timer.", "If time runs out, help calmly and confidently."],
    say: ["Do you want to put on the red shoes or the blue shoes?", "Can you beat the timer?", "It's cold outside. You can wear your coat or carry it."],
    avoid: [["Repeating 'Put your shoes on!' 20 times", "Repetition without follow-through teaches them they can ignore you."], ["Fighting over the coat", "Let natural consequences teach (bring the coat — they'll ask for it)."]],
    after: ["Practice putting shoes on when not in a hurry.", "Choose easy-on shoes (velcro, slip-ons).", "Leave extra time for 'doing it myself'."],
    p: ["choices", "autonomy", "natural-cons", "playful"]
  },

  // ───────────── SCREENS ─────────────
  {
    id: "screen-turn-off", cat: "screens", t: "Meltdown when I turn off the iPad / TV", age: [18, 60],
    q: ["meltdown when I turn off the iPad", "screams when TV goes off", "tantrum when screen time ends", "throws tablet when I take it", "angry when YouTube stops", "freaks out when I take the phone"],
    brain: "Screens are designed to hold attention and deliver constant rewards. When the screen turns off suddenly, the brain experiences a sharp drop in stimulation. Toddlers don't have the skills to manage that disappointment yet.",
    now: ["Give a warning before it ends (better: end after 'one more episode', not mid-video).", "Turn it off calmly and confidently.", "Name the disappointment, then stay with them.", "Offer the next activity — something physical or connecting."],
    say: ["The show is done. You're so sad it's over.", "I know! You love that show. It'll be there tomorrow.", "Let's go jump on the cushions!"],
    avoid: [["Turning it back on to stop the tantrum", "Teaches that tantrums bring the screen back."], ["\"That's it, no more iPad ever!\"", "Big threats you can't follow through on lose meaning."]],
    after: ["Set screen time at predictable times, with a clear end (episode-based is easier than time-based).", "Use the 'off is off' rule consistently.", "AAP: 2–5 years about 1 hour/day of high-quality content, ideally co-viewed."],
    p: ["screens-aap", "dont-negotiate", "warning", "name-tame"]
  },
  {
    id: "screen-asks-all-day", cat: "screens", t: "Asks for the iPad / TV all day long", age: [18, 60],
    q: ["asks for iPad all day", "wants TV all the time", "begs for phone", "obsessed with screens", "wants YouTube all day", "always asking for tablet"],
    brain: "Screens are very rewarding to developing brains. When screen access is unpredictable, toddlers keep asking because the answer might be yes this time.",
    now: ["Answer with your predictable plan, not a new decision each time.", "Acknowledge the wish.", "Redirect to a specific activity.", "Keep devices out of sight."],
    say: ["TV is after nap. Right now is play time.", "You love your show. It's not TV time yet.", "Let's build a train track! Want to help me?"],
    avoid: [["Saying 'maybe later' every time", "Vague answers keep the asking going."], ["Using screens as the main reward", "Makes screens even more valuable."]],
    after: ["Use a visual schedule that shows TV time.", "Keep devices charged in a drawer, not visible.", "Have a box of 'boredom busters' ready (play dough, stickers, blocks)."],
    p: ["screens-aap", "routine", "dont-negotiate"]
  },
  {
    id: "screen-restaurant", cat: "screens", t: "Only behaves in restaurants/stores with a phone", age: [18, 60],
    q: ["needs phone to sit in restaurant", "only quiet with tablet", "can't eat out without screens", "screams in restaurant without phone"],
    brain: "If screens are the only tool for waiting, toddlers never get a chance to practice the skill of waiting. Learning to wait happens in small doses with your support.",
    now: ["Bring a small 'restaurant kit' (stickers, crayons, small toys).", "Engage them in conversation and simple games (I spy).", "Order their food quickly.", "Take a short walk if they get restless."],
    say: ["Let's play I spy while we wait!", "Can you find something red?", "Our food is coming. Let's count the people with glasses."],
    avoid: [["Removing screens entirely in one go at a long dinner", "Start small — success builds the skill."], ["Expecting 1-hour restaurant meals", "Toddlers can sit for about 15–20 minutes."]],
    after: ["Practice waiting at home (sit for snack, play waiting games).", "Choose family-friendly restaurants and go at quieter times.", "Gradually reduce screen use in public."],
    p: ["practice", "screens-aap", "serve-return"]
  },
  {
    id: "screen-hits-after", cat: "screens", t: "Aggressive or wild after watching videos", age: [18, 60],
    q: ["aggressive after watching TV", "wild after iPad", "hits after screen time", "crazy behavior after YouTube", "irritable after tablet"],
    brain: "Fast-paced videos flood the brain with stimulation. When they stop, the nervous system has to readjust, and many toddlers become dysregulated. Fast content makes this worse than slow-paced shows.",
    now: ["Recognize it's a regulation issue, not just behavior.", "Move to a calming physical activity (heavy work: push, carry, jump).", "Keep your tone calm and slow.", "Offer a snack and water."],
    say: ["Your body has a lot of energy. Let's push the wall really hard!", "Let's carry these books to the shelf — they're heavy!", "Big breaths… smell the flower, blow the candle."],
    avoid: [["\"Calm down right now!\"", "They can't calm down on command; they need help."], ["Fast-paced content before bed or before outings", "Increases dysregulation at important moments."]],
    after: ["Choose slower shows (calm, real-life pace).", "Watch together and talk about it.", "Shorten or remove screens if aggression continues."],
    p: ["screens-aap", "regulate-self", "hungry-tired"]
  },

  // ───────────── SIBLINGS ─────────────
  {
    id: "sib-new-baby-regression", cat: "siblings", t: "Acting like a baby since the new baby arrived", age: [18, 60],
    q: ["acting like a baby since new baby", "regressed after sibling was born", "wants a bottle again", "baby talk since baby came", "potty accidents after new baby", "wants to be carried all the time now"],
    brain: "Regression after a new sibling is very common and temporary. Your toddler is asking, 'Do you still love me like you love the baby?' Acting younger is a way to get the care the baby gets.",
    now: ["Meet the need for closeness — it's not 'spoiling'.", "Play along a little (baby games together).", "Reassure them of their special place.", "Highlight benefits of being big, without pressure."],
    say: ["You want to be my baby too. You'll always be my baby.", "Let me rock my big baby for a minute!", "I love being your mommy."],
    avoid: [["\"You're a big boy now, stop acting like a baby!\"", "Shame increases the insecurity behind the regression."], ["Punishing potty accidents", "Accidents are a common stress response."]],
    after: ["Give 10–15 minutes of daily one-on-one time.", "Ask visitors to greet the toddler first.", "Keep their routines as similar as possible."],
    p: ["special-time", "mgi", "safe-space"]
  },
  {
    id: "sib-fighting", cat: "siblings", t: "Siblings fighting over toys", age: [18, 60],
    q: ["siblings fighting over toys", "kids keep fighting", "brother and sister won't stop fighting", "they fight all day", "screaming over the same toy"],
    brain: "Sibling conflict is normal and is actually where children learn negotiation, sharing and empathy. But toddlers need lots of adult support because their skills are very new.",
    now: ["Step in calmly, especially if someone could get hurt.", "Describe what you see without taking sides.", "Help them find solutions.", "Separate if needed — not as punishment, but as a reset."],
    say: ["You both want the truck. That's a problem. What can we do?", "Leo is using it now. Ava, it'll be your turn next. I'll help you wait.", "Let's set a timer for turns."],
    avoid: [["\"Who started it?\"", "This turns you into a judge and encourages blame."], ["Always making the older child give in", "Builds resentment toward the younger sibling."]],
    after: ["Have some 'special toys' that don't have to be shared.", "Teach turn-taking with timers.", "Praise cooperation: 'You two figured it out together!'"],
    p: ["sportscast", "can-not-wont", "positive-opposite"]
  },
  {
    id: "sib-jealous-feeding", cat: "siblings", t: "Acts out every time I feed or hold the baby", age: [18, 60],
    q: ["acts out when I nurse the baby", "misbehaves when I feed baby", "jealous when I hold the baby", "gets into trouble when baby is feeding", "wants attention when I'm with the baby"],
    brain: "Feeding time is when your attention is most 'locked'. Your toddler notices and tries to reclaim it — even negative attention feels better than none.",
    now: ["Prepare a special 'nursing basket' with activities only for this time.", "Include your toddler: read a book or sing together while you feed.", "Narrate your toddler's needs too.", "Stay calm if they act out."],
    say: ["Come sit with us! Let's read your book while the baby eats.", "You want me too. When baby's done, it's you and me time.", "Can you help? Pick a song for us."],
    avoid: [["\"Leave me alone, I'm feeding the baby!\"", "Pushes your toddler away at a sensitive moment."], ["Ignoring dangerous behavior", "Safety first — calmly pause feeding if needed."]],
    after: ["Have a toddler 'special box' only for baby feeding time.", "Talk about the baby as 'our baby' and highlight the toddler's role.", "Make one-on-one time a daily ritual."],
    p: ["special-time", "attention", "serve-return"]
  },
  {
    id: "sib-says-hate-baby", cat: "siblings", t: "Says \"I hate the baby\" or \"Send her back\"", age: [24, 60],
    q: ["says I hate the baby", "wants us to send the baby back", "says the baby should go away", "doesn't like his new brother", "says mean things about the baby"],
    brain: "Your toddler is expressing real feelings — loss, jealousy, confusion. Words like 'hate' are how a toddler says 'This is hard'. Feelings that are accepted soften; feelings that are forbidden grow.",
    now: ["Stay calm and curious — this is honest, not evil.", "Accept the feeling without agreeing with the action.", "Reflect what might be hard for them.", "Reassure them of your love."],
    say: ["Sometimes you wish the baby wasn't here. That makes sense — things changed a lot.", "You can tell me all your feelings. I still love you so much.", "What's the hardest part about the baby?"],
    avoid: [["\"Don't say that! You love your sister!\"", "Teaches them to hide feelings, which can come out as aggression."], ["Telling them how lucky they are", "Dismisses their experience."]],
    after: ["Read books about mixed feelings toward siblings.", "Play with dolls to express feelings.", "Notice and enjoy moments of connection between them."],
    p: ["feelings-ok", "name-tame", "special-time"]
  },
  {
    id: "sib-compares", cat: "siblings", t: "\"You love her more!\" / constant comparison", age: [30, 60],
    q: ["says I love her sister more", "you love the baby more", "it's not fair she got more", "always comparing with sibling", "thinks I favor the other one"],
    brain: "Children are very sensitive to fairness and their place in the family. 'You love her more' often means 'I need to feel special right now'.",
    now: ["Don't argue or prove you love them equally.", "Focus on their uniqueness.", "Offer connection right now.", "Avoid comparing children."],
    say: ["There's only one YOU. I love you in a special way that's just for you.", "Do you need some me-and-you time? Let's do it.", "You feel like your sister got more. Tell me about it."],
    avoid: [["\"I love you both exactly the same!\"", "Doesn't address the need for individual attention."], ["\"Why can't you be like your brother?\"", "Comparisons fuel rivalry and hurt self-worth."]],
    after: ["Give each child individual time regularly.", "Focus on needs instead of equality: give what each child needs.", "Celebrate each child for who they are."],
    p: ["special-time", "mgi", "serve-return"]
  }
];
