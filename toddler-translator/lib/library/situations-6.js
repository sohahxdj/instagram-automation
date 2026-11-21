// Potty Training / When YOU Are Struggling

module.exports = [
  // ───────────── POTTY ─────────────
  {
    id: "potty-refuses", cat: "potty", t: "Refuses to sit on the potty", age: [18, 48],
    q: ["refuses to sit on potty", "won't use the potty", "screams when I put her on the toilet", "not interested in potty training", "says no to potty"],
    brain: "Potty learning works best when the child is developmentally ready (physically and emotionally). Pressure often leads to resistance and holding.",
    now: ["Back off pressure — it's okay to pause.", "Keep the potty available and familiar.", "Let them sit with clothes on, read books.", "Make it their idea."],
    say: ["The potty is here when your body is ready.", "Teddy wants to try the potty! Can you show him?", "You can sit with your pants on, just to try."],
    avoid: [["Forcing them to sit for long periods", "Creates fear and battles."], ["Comparing with other kids", "Every child has their own timeline."]],
    after: ["Watch for readiness signs (dry for 2 hours, interest, hiding to poop).", "Read potty books.", "Model and talk about using the toilet."],
    p: ["readiness", "autonomy", "playful"]
  },
  {
    id: "potty-accidents", cat: "potty", t: "Keeps having accidents after training", age: [24, 60],
    q: ["keeps having accidents", "pees in pants", "was potty trained now has accidents", "accidents at daycare", "wets himself"],
    brain: "Accidents are normal during learning and often increase with stress, illness, constipation or being too busy playing to notice body signals.",
    now: ["Stay calm and neutral.", "Help them clean up.", "Remind them gently.", "Look for patterns."],
    say: ["Oops, your body didn't make it. Let's get clean clothes.", "Next time, when you feel the pee, run to the potty!", "Accidents happen while learning."],
    avoid: [["Shaming or punishing", "Increases stress and accidents."], ["\"You're a big kid, you should know better!\"", "Shame makes it worse."]],
    after: ["Remind them before transitions (leaving the house, before naps).", "Check for constipation.", "If accidents return after months of success, talk to your pediatrician (it can be a sign of a urinary infection or constipation)."],
    p: ["readiness", "natural-cons", "regulate-self"]
  },
  {
    id: "potty-poop-withholding", cat: "potty", t: "Holds poop / afraid to poop in the potty", age: [24, 60],
    q: ["afraid to poop in the potty", "holds in poop", "only poops in diaper", "won't poop on toilet", "constipated scared to poop"],
    brain: "Many children fear pooping in the toilet (the feeling of letting go, the splash, a past painful poop). Holding can lead to constipation, which makes it hurt more — a cycle.",
    now: ["Allow a diaper for poop if needed (reduce pressure).", "Make sure they have a footstool (feet need support).", "Stay calm and reassuring.", "Talk to your pediatrician about constipation."],
    say: ["Your body needs to poop. It's okay.", "You can poop in the diaper in the bathroom. Next step is the potty.", "Feet on the stool, big breaths, blow bubbles."],
    avoid: [["Forcing them to poop on the toilet", "Increases fear and holding."], ["Making faces about poop", "Creates shame."]],
    after: ["Offer high-fiber foods and water.", "Sit on the potty after meals (natural timing).", "Read books about poop."],
    p: ["readiness", "regulate-self"]
  },
  {
    id: "potty-public-toilets", cat: "potty", t: "Scared of public toilets / auto-flush", age: [24, 60],
    q: ["afraid of public toilets", "scared of automatic flush", "won't use the toilet outside", "screams in public bathroom"],
    brain: "Public toilets are loud, big and unpredictable. Automatic flushes can be very scary.",
    now: ["Cover the sensor with a sticky note.", "Hold them securely.", "Use a portable potty seat.", "Validate the fear."],
    say: ["The loud flush scared you. I'll cover it so it waits.", "I'll hold you so you're safe.", "You did it in a big toilet!"],
    avoid: [["\"Don't be silly!\"", "Dismisses fear."], ["Forcing them", "Creates more fear."]],
    after: ["Bring post-it notes and a portable seat.", "Practice in different bathrooms.", "Read books about public toilets."],
    p: ["prep", "safe-space"]
  },

  // ───────────── PARENT ─────────────
  {
    id: "parent-yelled", cat: "parent", t: "I yelled at my child and feel terrible", age: [12, 60],
    q: ["I yelled at my toddler", "I lost my temper", "I screamed at my child", "feel guilty for yelling", "I snapped at my kid"],
    brain: "Every parent loses their temper sometimes. Research on 'rupture and repair' shows that what matters is coming back to repair — this teaches children that relationships survive conflict.",
    now: ["Take a breath and calm your own body first.", "Go back to your child when you're calm.", "Apologize simply — without excuses or blame.", "Reconnect."],
    say: ["I'm sorry I yelled. That was too loud. It wasn't your fault I yelled.", "I was frustrated, and I'm working on calming down.", "I love you, even when we have hard moments."],
    avoid: [["\"I'm sorry I yelled, but you made me so mad!\"", "Puts the blame on the child."], ["Ignoring it and moving on", "Misses a chance to model repair."]],
    after: ["Identify your triggers (tired, hungry, rushed).", "Make a plan for next time: step away, breathe.", "Be kind to yourself — repair is the goal, not perfection."],
    p: ["repair", "regulate-self"]
  },
  {
    id: "parent-overwhelmed", cat: "parent", t: "I'm overwhelmed and at my limit", age: [12, 60],
    q: ["I'm overwhelmed", "I can't do this anymore", "I'm so tired of this", "I'm at my breaking point", "I need a break", "touched out"],
    brain: "Parenting toddlers is intense. When you're depleted, your own 'upstairs brain' goes offline too. Taking care of yourself is not selfish — it's essential.",
    now: ["Make sure your child is safe (crib, safe room).", "Step away for a moment if needed.", "Breathe slowly: in for 4, out for 6.", "Reach out to someone — partner, friend, family."],
    say: ["(To yourself) This is hard. I'm doing my best.", "(To child) Mommy needs a minute to calm down. I'll be right back.", "(To partner) I need help right now."],
    avoid: [["Pushing through when you're about to explode", "Increases the chance of saying or doing something you regret."], ["Isolating yourself", "Support is a protective factor."]],
    after: ["Build small breaks into your day.", "Ask for and accept help.", "If you feel hopeless or have thoughts of harming yourself or your child, reach out to a professional immediately (in the US: call or text 988, or the National Parent Helpline 1-855-427-2736)."],
    p: ["regulate-self", "repair"]
  },
  {
    id: "parent-partner-disagree", cat: "parent", t: "My partner and I disagree on discipline", age: [12, 60],
    q: ["my husband yells at our toddler", "we disagree on discipline", "partner spanks", "my partner is too strict", "dad is too soft"],
    brain: "Most parents bring their own childhood experiences into parenting. Disagreement is normal; consistency matters for children.",
    now: ["Avoid arguing in front of your child.", "Support each other in the moment.", "Talk privately later.", "Agree on a few key rules."],
    say: ["(To partner later) Can we talk about what happened?", "What do we want our child to learn?", "Let's agree on 3 rules we both enforce."],
    avoid: [["Undermining each other in front of the child", "Confuses children."], ["Blaming", "Puts your partner on the defensive."]],
    after: ["Read a parenting book together.", "Agree on a plan for common situations.", "Consider a parenting class."],
    p: ["sturdy", "no-spank", "routine"]
  },
  {
    id: "parent-grandparents", cat: "parent", t: "Grandparents undo my rules / spoil them", age: [12, 60],
    q: ["grandparents spoil my kid", "grandma gives candy", "in-laws don't follow my rules", "grandparents let him do anything"],
    brain: "Children can handle different rules in different places (home vs. grandma's), as long as the main safety rules are consistent.",
    now: ["Pick your battles — focus on safety.", "Talk to grandparents privately.", "Explain your why.", "Appreciate their help."],
    say: ["(To grandparents) We're working on bedtime. Can you help us by…", "Thank you for loving them so much.", "(To child) At Grandma's house, rules are a little different."],
    avoid: [["Arguing in front of the child", "Puts the child in the middle."], ["Expecting grandparents to do everything your way", "Leads to conflict."]],
    after: ["Agree on a few non-negotiables.", "Share resources or articles.", "Value the relationship."],
    p: ["sturdy", "routine"]
  }
];
