# Instagram agent skill pack (local copy)

Source: https://github.com/Jakeschincariol/instagram-agent-skill (MIT, see IG-SKILLS-LICENSE), 13 skills, installed project-local.
Reviewed before install: Markdown instructions + 5 offline Python tools, no network, no login, never posts.

Local patches (Arabic support): word regex accepts Arabic in hookscore.py, beats.py, swipe.py, detect.py,
caption.py hashtags; hookscore.py adds Gulf-Arabic stakes/number words, weak openers, 2nd-person-feminine
address and «لا…» / feminine-imperative openers, slower spoken rate for Arabic.

Voice file: .claude/instagram/voice.md (copy it to ~/.claude/instagram/voice.md in a fresh container:
  mkdir -p ~/.claude/instagram && cp .claude/instagram/voice.md ~/.claude/instagram/)

## brainscore.py (local addition)
`ig-reel/brainscore.py` scores a reel script or a carousel on six "brain" channels
(attention, emotion, memory, language, vision, hearing), draws a retention/swipe
curve and a predicted VIRAL SCORE card in brand colours. Text heuristics only;
recalibrate against real Instagram retention graphs once insights are available.
