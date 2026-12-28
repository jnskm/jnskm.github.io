"""Lyrics for four pages and corrections on three, from the owner's Suno library (read 2026-12-28). Run once, from the repository root.
Labels and dividers are left out. Check The Heart: the recording sings the text of version 3c7f1805, then the outro of 3669845a."""
C = {}
C["all-i-got"] = """Two coins in my hand
Don’t look like much to man
But You see what I bring
You hear everything

Hard days, empty plate
Still I show up and wait
You don’t count the gold
You just want my soul

{c}

Rich ones gave from their wealth
I give from nothin’ else
I give my fear and fight
You say that’s alright

Tired hands, worn-out shoes
Not much left to lose
But I lift it high
And I testify

{c}

She gave two coins, and You called it gold
She gave her all, though the world said no
She didn’t wait till life was fine
She gave in faith, and You called it mine

So I’m not waitin’ to have it all
I give You now — I give it small
You’re not askin’ for a show
You just want my soul to grow

{c}""".replace("{c}", """All I got — I give it up
You are enough — You fill my cup
Don’t know how — but I believe
You won’t leave — You’re here with me""")
C["lean"] = """{c}

Hard times come, but I don’t break.
His love is real, it’s not fake.
I whisper His name, and He draws near,
I’m not alone, He calms my fear.

{c}

Used to be scared of what they’d say,
Now I just pray and walk His way.
They want likes, I want life,
He gives me joy, even in strife.

One little word—just say His name,
Everything shifts, nothing’s the same.
Peace like a river, flows through me,
That’s what it means to be truly free.

{c}

Not trapped by fear, I’ve been set free.
The Lord is near, He walks with me.
He gives me life, full and true—
And what He gave, He’ll give to you.""".replace("{c}", """I lean on the Lord, yeah, every day.
Don’t care what people say.
He gives me peace, He makes a way.
I lean on the Lord, yeah—come what may.""")
C["look-to-jesus"] = """We try to find peace in a busy day,
Checkin’ boxes, hopin’ stress goes away.
But every time we finish one,
Another task has just begun.

{c}

The more we try, the more we fall,
The list gets longer — we lose it all.
But when we fix our eyes above,
We find deep rest in perfect love.

{c}

You don’t need to have it all together.
You don’t need to prove your worth to anyone ever.
It’s loud out there — but God gives peace.
He’s steady. He’s close. Let the worry cease.

{c}""".replace("{c}", """Don’t look around — look to Jesus.
Don’t stress at home, at work, or church — He sees us.
Don’t carry the weight of what people say,
Let the Lord be our peace today.""")
C["check-the-heart"] = """They all looked strong, they all looked tall
But God said, No — not that one at all
Samuel looked, but God could see
The smallest boy was meant to be king

David came in from tending sheep
No big talk, no shoes on his feet
But God said, Yep, that’s the one
’Cause I don’t choose like humans done

Wait. What? 마음을 봐
Don’t judge quick, play it smart
Eyes see looks, but that’s not the art
God sees deep — check the heart
Wait. What? 마음을 봐
That’s where real love gets its spark

My dog don’t care what you wear or say
She reads your heart in a quiet way
She don’t rush, just takes her time
She’s got that grace that feels like mine

Sometimes people hide their pain
Behind a frown or walking in rain
But if you pause, and stay a beat
You just might find a soul that’s sweet

잠깐만요 — 마음을 봐
겉모습보다 깊은 게 많아
눈으로는 다 못 봐요
진심은 느껴야 보여요
잠깐만요 — 마음을 봐
진짜 좋은 건 거기서 시작돼

The Lord don’t look like we look out
He sees the soul, not the clout
People see faces, height, and fame
But God’s heart calls a different name

Check the heart — yeah, that’s the start
Where kings are found, and love takes part

The Lord sees more than face or name
He sees the heart — it’s not a game
So when you choose, or feel unsure
Check the heart — that’s what’s pure"""
PH = "[Verse 1]\n(Add lyrics here)\n\n[Chorus]\n(Add lyrics here)"
FIX = [("gods-got-me", "I might feel shaken, but I’m…\n", "I might feel shaken, but I’m never lost\n"),
       ("gods-got-me", "\n\nYeah, I’m safe and sound\n", "\n\nGod’s got me, yeah, I’m safe and sound\n"),
       ("show-up", "God just asked for", "God just asks for"),
       ("need-time-alone", "friends all gather round", "friends all gathered ’round")]
for slug, old, new in [(s, PH, t) for s, t in C.items()] + FIX:
    p = f"_music/{slug}.md"; t = open(p, encoding="utf-8").read(); assert t.count(old) == 1, (slug, t.count(old))
    open(p, "w", encoding="utf-8").write(t.replace(old, new))
