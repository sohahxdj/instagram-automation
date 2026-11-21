// Not Listening & "No!" / Dressing, Teeth & Bath / Public Places

module.exports = [
  // ───────────── LISTENING ─────────────
  {
    id: "listen-ignores", cat: "listening", t: "Ignores me — acts like they don't hear", age: [18, 60],
    q: ["ignores me", "doesn't listen", "acts like he can't hear me", "I have to repeat myself 10 times", "never listens", "pretends not to hear me"],
    brain: "Toddlers have 'single-channel attention' — when they're focused on something, they truly may not process your words. Calling from across the room rarely works.",
    now: ["Walk over, get down to their level, and make eye contact.", "Touch their shoulder gently and say their name.", "Give one short, clear instruction.", "Help them follow through."],
    say: ["{name}, look at me. It's time to wash hands.", "Can you tell me what we're doing next?", "Let's do it together."],
    avoid: [["Repeating louder and louder from another room", "Teaches them that the first 9 times don't matter."], ["\"Why don't you ever listen?!\"", "Labels don't help them focus."]],
    after: ["Practice listening games (Simon Says, Red Light Green Light).", "Give fewer instructions and follow through every time.", "Notice when they listen: 'You came right away!'"],
    p: ["low-words", "positive-opposite", "connect-redirect"]
  },
  {
    id: "listen-says-no", cat: "listening", t: "Says \"NO!\" to everything", age: [15, 48],
    q: ["says no to everything", "always says no", "no is her favorite word", "refuses everything", "defiant toddler says no", "toddler no phase"],
    brain: "The 'no' phase is a healthy sign of growing independence. Saying 'no' helps toddlers discover they're separate people with their own will.",
    now: ["Don't take it personally — it's a developmental phase.", "Turn questions into statements or choices.", "Use humor.", "Keep firm on things that matter."],
    say: ["Do you want to walk or hop to the bath?", "(Playfully) Oh no! Don't put your shoes on! Don't you dare!", "It's time for bath. You can bring your duck."],
    avoid: [["Asking yes/no questions: 'Do you want to take a bath?'", "Invites a 'no' answer."], ["Getting into a battle of wills", "No one wins; it just escalates."]],
    after: ["Offer choices often throughout the day.", "Give them small chances to say 'no' safely (e.g., 'Do you want more water?').", "Praise cooperation and flexibility."],
    p: ["choices", "autonomy", "playful"]
  },
  {
    id: "listen-runs-away", cat: "listening", t: "Runs away when I call (or in parking lots)", age: [15, 60],
    q: ["runs away from me", "runs off in the parking lot", "runs into the street", "laughs and runs when I call", "bolts in public", "won't hold my hand"],
    brain: "To your toddler, running away is a fun chase game. They don't understand danger yet. Their impulse control and understanding of cars and traffic is still years away.",
    now: ["Safety first: catch them calmly and hold them.", "Use a firm, serious tone (different from your playful tone).", "State the rule simply.", "Hold hand or carry in dangerous areas — non-negotiable."],
    say: ["Stop! I won't let you run in the parking lot. Cars can't see you.", "Hold my hand or I'll carry you.", "Parking lot rule: hands on the car."],
    avoid: [["Chasing while laughing", "Makes it a game."], ["Long explanations about cars", "In danger, short and firm works best."]],
    after: ["Practice 'Stop!' games at home and in the park (Red Light, Green Light).", "Teach 'hand on the car' rule.", "Use a stroller or carrier in busy places."],
    p: ["sturdy", "practice", "i-wont-let"]
  },
  {
    id: "listen-testing", cat: "listening", t: "Does the exact thing I just said not to do", age: [15, 60],
    q: ["does it again right after I say no", "tests limits all day", "looks at me and does it anyway", "keeps doing what I told her not to", "defiant smiles and does it"],
    brain: "Toddlers are scientists: they test rules to see if they're real and consistent. Looking at you while doing it means 'Is this rule still true?'",
    now: ["Stay calm and confident — act, don't repeat.", "Calmly stop the behavior with your body.", "Restate the rule briefly.", "Follow through with a logical consequence if needed."],
    say: ["I won't let you climb the table. I'm going to help you down.", "Tables are for eating. You can climb the couch cushions.", "You're checking if the rule is still true. It is."],
    avoid: [["\"Did you hear what I said?!\"", "They did. They're testing, not deaf."], ["Changing the rule depending on your mood", "Inconsistency means more testing."]],
    after: ["Have few rules, but enforce them consistently.", "Offer 'yes' spaces where they can climb, jump and explore.", "Praise when they remember a rule."],
    p: ["sturdy", "i-wont-let", "do-not-dont", "positive-opposite"]
  },
  {
    id: "listen-cleanup", cat: "listening", t: "Refuses to clean up toys", age: [18, 60],
    q: ["won't clean up toys", "refuses to tidy up", "won't put toys away", "cleanup time battle", "leaves toys everywhere"],
    brain: "To a toddler, a big mess is overwhelming and cleanup feels like the end of fun. They need it broken into small, playful steps.",
    now: ["Break it into tiny tasks ('all the blue blocks').", "Make it a game: races, songs, basketball into the bin.", "Do it together.", "Celebrate when done."],
    say: ["Let's see who can put away the most cars!", "You get the blocks, I'll get the books.", "Cleanup song time! 🎶"],
    avoid: [["\"Clean up your room!\" (too big)", "Overwhelms them."], ["Throwing toys away as punishment", "Creates fear but doesn't teach."]],
    after: ["Fewer toys out at once (toy rotation).", "Picture labels on bins.", "Make cleanup part of the routine before each transition."],
    p: ["playful", "positive-opposite", "routine"]
  },
  {
    id: "listen-whining-no-cooperate", cat: "listening", t: "Only listens when I yell", age: [24, 60],
    q: ["only listens when I yell", "have to scream to get him to listen", "doesn't listen until I shout", "only responds when I'm angry"],
    brain: "If yelling is the moment you finally follow through, children learn that the calm requests are 'optional'. It's a pattern, not a character flaw — and patterns can change.",
    now: ["Get close, make eye contact, speak calmly — once.", "Follow through right away (help them do it).", "Notice your own stress level.", "Repair if you yell."],
    say: ["I said it once. Now I'll help you.", "Let's do it together.", "I'm sorry I yelled earlier. I'm learning to say things calmly."],
    avoid: [["Counting to 3 with threats", "Can become a power struggle."], ["Waiting until you're furious to act", "That's what teaches them to wait for yelling."]],
    after: ["Calm request → help → follow through every time.", "Fill your own tank: rest, support, time off.", "Praise listening without yelling."],
    p: ["regulate-self", "sturdy", "repair", "positive-opposite"]
  },

  // ───────────── ROUTINES ─────────────
  {
    id: "rout-teeth", cat: "routines", t: "Won't brush teeth", age: [12, 60],
    q: ["won't brush teeth", "fights toothbrushing", "screams when brushing teeth", "clamps mouth shut", "refuses toothbrush"],
    brain: "Toothbrushing feels invasive: someone else putting something in your mouth. Toddlers want control, and sometimes the sensation is uncomfortable.",
    now: ["Let them brush first, then you 'check' it.", "Make it playful.", "Give choices.", "Keep it short (2 minutes) but consistent."],
    say: ["You brush first, then it's my turn to find the sugar bugs!", "Do you want the blue or the green toothbrush?", "Let's brush the teddy's teeth too!"],
    avoid: [["Forcing roughly", "Creates fear and makes brushing a battle."], ["Skipping it to avoid a fight", "Dental health is important; consistency helps."]],
    after: ["Brush together so they can copy you.", "Try a toothbrushing song or timer.", "Choose a soft brush and mild-flavored toothpaste."],
    p: ["choices", "playful", "autonomy"]
  },
  {
    id: "rout-dressing", cat: "routines", t: "Fights getting dressed", age: [15, 60],
    q: ["fights getting dressed", "won't get dressed", "takes clothes off", "refuses to wear clothes", "screams when putting on clothes"],
    brain: "Getting dressed involves many steps and interrupts play. Some toddlers are also sensitive to tags, seams or textures.",
    now: ["Offer limited choices.", "Let them do parts themselves.", "Make it playful (talking clothes!).", "Check for sensory discomfort."],
    say: ["Pick: dinosaur shirt or rainbow shirt?", "Where did your arm go? Oh! There it is!", "You put on your pants, I'll do the socks."],
    avoid: [["Rushing and forcing clothes on", "Increases resistance."], ["Arguing about every piece of clothing", "Save energy for what matters."]],
    after: ["Choose clothes the night before.", "Soft, tag-free clothes if sensitive.", "Picture chart for dressing steps."],
    p: ["choices", "autonomy", "playful"]
  },
  {
    id: "rout-bath-fight", cat: "routines", t: "Screams at bath time / won't get in or out", age: [12, 60],
    q: ["screams in the bath", "won't take a bath", "afraid of the bath", "won't get out of the bath", "hates hair washing"],
    brain: "Bath fears often come from water in the eyes, the drain sound, or slipping. Not wanting to get out is about leaving fun.",
    now: ["Find out the cause: fear or not wanting to stop?", "Offer control: they pour water, pull the plug, choose toys.", "Use a visor or washcloth for hair.", "Use a countdown to get out."],
    say: ["Water in your eyes is yucky. Let's use the cup to keep water away.", "You can pull the plug when it's time!", "5 more splashes, then towel time."],
    avoid: [["Pouring water on their head suddenly", "Increases fear."], ["Dragging them out mid-play", "Use a warning first."]],
    after: ["Play bath games with dolls outside the bath.", "Make bath part of a calm evening routine.", "Not every day is necessary — every 2–3 days is fine for most toddlers."],
    p: ["warning", "autonomy", "prep"]
  },
  {
    id: "rout-hair", cat: "routines", t: "Won't let me brush hair or cut nails", age: [12, 60],
    q: ["won't let me brush her hair", "screams during haircut", "won't let me cut nails", "fights hair combing", "afraid of haircuts"],
    brain: "Hair brushing and nail cutting can be truly uncomfortable for sensitive toddlers. Fear of the unknown also plays a role at haircuts.",
    now: ["Use gentle tools (detangler spray, wide comb).", "Distract with songs, videos or a mirror.", "Let them practice on a doll.", "Do it during calm moments (e.g., nails while sleeping)."],
    say: ["Let's brush Dolly's hair first.", "I'll count to 10 and then we're done.", "This is a little uncomfortable. I'll be gentle."],
    avoid: [["\"It doesn't hurt!\"", "It might hurt or feel uncomfortable to them."], ["Holding them down roughly", "Creates fear for next time."]],
    after: ["Short hairstyles if hair is a daily battle.", "Read books about going to the barber.", "Practice at home."],
    p: ["prep", "practice", "name-tame"]
  },
  {
    id: "rout-diaper-poop-hide", cat: "routines", t: "Hides to poop / refuses diaper change", age: [15, 48],
    q: ["hides behind the couch to poop", "won't let me change poopy diaper", "runs away from diaper change", "hides when pooping"],
    brain: "Hiding to poop is a sign of growing body awareness and a desire for privacy — often a sign of readiness for potty learning.",
    now: ["Respect the need for privacy.", "Tell them what's coming.", "Make the change quick and positive.", "Note the readiness sign."],
    say: ["You like privacy when you poop. That's okay!", "Let's change your diaper so your body feels comfy.", "Next time, maybe you can poop in the potty!"],
    avoid: [["Shaming poop: \"Ew, gross!\"", "Creates shame around body functions."], ["Forcing potty right away", "Pressure can cause withholding."]],
    after: ["Introduce a potty in the bathroom.", "Read potty books.", "Watch for other readiness signs."],
    p: ["readiness", "autonomy"]
  },

  // ───────────── PUBLIC ─────────────
  {
    id: "pub-store-tantrum", cat: "public", t: "Tantrum in the grocery store / Target", age: [15, 60],
    q: ["tantrum in the store", "screaming in target", "meltdown at walmart", "tantrum in grocery store", "everyone is staring at us", "public meltdown"],
    brain: "Stores are overstimulating (lights, noise, colorful products at their eye level) and full of things they want. Add hunger or fatigue and a meltdown is very likely.",
    now: ["Remember: the people watching don't matter. Your child does.", "Calmly move to a quieter spot if possible.", "Stay calm, keep them safe, use few words.", "Leave if needed — it's okay."],
    say: ["You really want that toy. We're not buying it today.", "I'm right here. Let's go to a quieter spot.", "Let's put it on your wish list!"],
    avoid: [["Giving in to stop the embarrassment", "Teaches that public meltdowns work."], ["Shaming them: \"Everyone is looking at you!\"", "Adds shame to the overwhelm."]],
    after: ["Go after naps and meals.", "Preview the trip: 'We're buying milk and bread. No toys today.'", "Give them a job: hold the list, find the bananas."],
    p: ["prep", "hungry-tired", "sturdy", "regulate-self"]
  },
  {
    id: "pub-restaurant", cat: "public", t: "Can't sit still in a restaurant", age: [15, 60],
    q: ["can't sit in restaurant", "screaming in restaurant", "running around restaurant", "won't stay seated at restaurant", "loud at restaurants"],
    brain: "Sitting still and waiting are skills toddlers are still developing. Restaurants demand both, often at the end of the day.",
    now: ["Bring a small activity kit.", "Order quickly and ask for food early.", "Take short walks outside if needed.", "Keep expectations realistic."],
    say: ["Let's play I spy!", "We'll take a little walk and come back.", "When food comes, we eat at the table."],
    avoid: [["Expecting adult behavior", "Leads to frustration for everyone."], ["Yelling or threatening in public", "Adds stress."]],
    after: ["Practice 'restaurant' at home.", "Choose family-friendly places and times.", "Gradually extend time as they grow."],
    p: ["practice", "prep", "hungry-tired"]
  },
  {
    id: "pub-wants-toy", cat: "public", t: "Begs for every toy and candy at checkout", age: [18, 60],
    q: ["begs for toys at the store", "wants candy at checkout", "wants everything in the store", "screams for a toy", "asks to buy everything"],
    brain: "Stores place products at toddler eye-level on purpose. Wanting things is normal; tolerating 'not today' is a skill that develops with practice.",
    now: ["Acknowledge the want.", "Hold the limit calmly.", "Use a 'wish list' (take a photo of the toy).", "Redirect to a job."],
    say: ["That's a cool truck! Let's take a picture for your wish list.", "We're not buying toys today. You can look.", "Can you help me find the milk?"],
    avoid: [["\"Maybe\" or \"we'll see\"", "Keeps the hope (and the begging) alive."], ["Buying something every trip", "Creates the expectation."]],
    after: ["Set the plan before the store.", "Avoid the toy aisle.", "Let them pick one small thing occasionally, announced in advance."],
    p: ["prep", "fantasy", "dont-negotiate"]
  },
  {
    id: "pub-shy-greeting", cat: "public", t: "Won't say hi or hides from people", age: [12, 60],
    q: ["won't say hi to people", "hides behind me", "shy with strangers", "won't talk to grandma", "won't say thank you"],
    brain: "Slow-to-warm-up is a normal temperament. Many toddlers need time to observe before engaging. Forcing greetings increases anxiety.",
    now: ["Don't force it.", "Model the greeting yourself.", "Give them time to warm up.", "Speak for them warmly."],
    say: ["(To adult) She likes to watch first. She'll say hi when she's ready.", "You can wave or high-five when you're ready.", "(Later) You were watching Grandma. She was happy to see you."],
    avoid: [["\"Don't be shy! Say hi!\"", "Labels the child and increases discomfort."], ["Forcing hugs or kisses", "Children should learn they're in charge of their bodies."]],
    after: ["Practice greetings with toys.", "Prepare before visits: 'We're going to see Aunt Lily.'", "Respect their temperament."],
    p: ["prep", "practice", "mgi"]
  },
  {
    id: "pub-plane-travel", cat: "public", t: "Screaming on an airplane / long car ride", age: [12, 60],
    q: ["screaming on airplane", "toddler on a plane", "long car ride crying", "can't sit on plane", "road trip with toddler"],
    brain: "Travel means confinement, disrupted routines, ear pressure and fatigue. It's genuinely hard for toddlers.",
    now: ["Offer something to suck/drink during takeoff and landing (ear pressure).", "Unwrap small new toys one at a time.", "Walk the aisle when possible.", "Stay calm — the people around you will be fine."],
    say: ["Your ears feel funny. Let's drink some water.", "Look! A surprise!", "We're almost there. You're doing great."],
    avoid: [["Worrying about everyone's opinion", "Your stress spreads to your child."], ["Bringing only one activity", "Toddlers need variety."]],
    after: ["Travel at nap time if possible.", "Pack snacks, wipes, and new small toys.", "Prepare with books about planes."],
    p: ["prep", "regulate-self", "hungry-tired"]
  }
];
