# Declare characters used by this game.
# define player_name="me"
define b = Character(_("Bob"), color="#db9c27")
define c = Character(_("Celosia"), color="#a53396")
define d = Character(_("Dionaea"), color="#63e963")
define h = Character(_("Helianthus"), color="#bd5329")
define e = Character(_("Entity"), color="#e3e7d2")
define m = Character(_("me"), color="#c8c8ff")

# This is a variable that is True if you've compared a VN to a book, and False
# otherwise.
default book = False

# The game starts here.
label start:

    # Start by playing some music.
    # play music "illurock.opus"

    scene bg black
    with fade
    
    

    "I wake up in the abyss. Having opened my eyes a few minutes earlier, I make the realization that I seem to be just floating here in this calm and eerie darkness." 
    "Figuring it was just some strange dream I just sit there in the void waiting for something to happen. Yet nothing does."
    "I've been sitting in emptiness for what seems like hours before I make the realization, nothing will happen unless I end up doing something." 
    

    menu:

        "So I think to myself, what should I do?"

        "Run off into the abyss to see if something happens":

            jump runOff

        "Continue sitting in the abyss":

            jump continueSit

label continueSit:
    "I continue sitting in the abyss. Nothing about my situation seems to change yet maybe that might be a good thing."
    

    menu:
        "However, I do wonder what might happen if I decide to move"
        
        "Actually run off this time":
            jump runOff

        "Continue sitting here":
            jump continueSitting

label continueSitting:
    "Hmm, this place is actually starting to feel kind of nice. Just nothing but me and the gentle coldness cradling me in this darkness."
    "I do wonder what's out there though. If I sit here any longer I might just not choose to do anything else"

    menu:
        
        "Run off":
            jump runOff

        "Sit here for good":
            jump sitForgood

label sitForgood:
    "Yeah, this was the right choice. Too much could've gone wrong if I decided to move. Too much responsibility."
    "Too many opportunities for mistakes. Sure, I may have missed out on something but sitting here forever sounds way better than whatever that could be." 

    "Your character stays in the abyss of their dreams forever. Not even getting to meet anything else. Although, it's not entirely bad."
    "They seem happy and content for the nothing that awaits them forever. This is obviously the end of this story."
    "An eternal ending of emptiness where your character experiences only their thoughts. A truly unsatisfying"
    "{b}BAD END{/b}."

    return


label runOff:
    #Change scene to rainbow glass

    "As I start running through the darkness, my surroundings softly shift, creating an almost beautifully incomprehensible blend of lights and shapes."
    "Panic starts rising through my chest before a weird almost forceful calmness gets put on me as a voice echoes inside my head."

    e "Welcome, young dreamer, it seems as if you stumbled somewhere you weren't supposed to be."
    
    $ player_name = renpy.input("I will put you back on track to where you should be but may I ask your name?")

    $ player_name = player_name.strip()

    e "Ah. [player_name], I see. Your journey here through dreams is just beginning. I must warn you the paths you seek are both filled with wonder and danger."
    
    m "I understand? I'm not really sure what you're talking about or even who you are?"
    e "You'll find out in good time but I'll leave that to you. Until then farewell, I'll take you to your real path."
    "The colors in front of me blur and once again fade to darkness before a forest appears in front of me."
    #change scene to forest
    "I decide to go further into the forest with a trail guiding my way through. I keep walking for what feels like a few minutes"
    menu:
        "After a while the path splits into 4 directions, a sunlit field, a nature infested path, a darkened tunnel, and a flowery dead end. Which should I choose?"

        "Sunny Field":
            jump sitForgood
        "Nature Path":
            jump sitForgood
        "Dark Tunnel":
            jump darkTunnel
        "Flowery End":
            jump sitForgood

label darkTunnel:
    "I chose to take the path forward into the dark tunnel. The tunnel seems to be out of place for somewhere like a forest, not to mention all of the weird symbols on and around the walls."
    "This place I ended up in also is tending towards being a lot of walking despite being an otherworldly environment.Although, something I noticed is that my body doesn't seem to be tired at all."
    "The tunnel winds deeper and deeper, almost unending. It almost makes me wonder if I made my way into some kind of purgatory."
    "The thought stops me in my tracks. What if this actually was supposed to be something like that? Did I actually die or something?"
    "I didn't think so but it could definitely be possible that I died at some point. But how?"

    menu:
        "My thoughts keep running inside my head until in front of me I see a potato? This place doesn't really seem like the kind of environment for any kind of vegetation so I wonder what could have caused this? What should I do about the potato?"

        "Touch it":
            jump touchIt
        "Tug it out of the ground":
            jump tugItOut
        "Walk away and keep going forward":
            jump walkAwayGoforit

label walkAwayGoforit:
    "I decided to ignore the potato as I have no idea what a weird potato could do to me if I interacted with it."
    "It could've been a trap or turned me into a radioactive potato man. The sky is the limit with possibilities."

    "Unfortunately, that seemed to be a bad idea. I kept walking on for who knows how long with no change in environment and with the potato having disappeared."
    "I don't know how long I've been trapped in these tunnels but I definitely feel as if I could've had a better ending. No matter how you put it this is a"
    "{b}BAD END{/b}."

    return

label touchIt:
    show bob happy 
    "The potato seems to start rumbling from the ground as it rapidly erects itself from the ground. I see what looks to be bulging muscles?"
    "I stare in awe as the potato stands towering above me despite only its torso being outside of the ground."
    m "Wow you're so-"

    b "Indominatible? Awesome? Perfect sculpted from Potatoey Goodness? I know, but compliments are wasted on me. I already know what I am and someone telling me otherwise won't change anything."
    m "How are you a thing? Who even are you? What even are you?"
    b "Me? I'm Bob the Potáto, but you can call me…"
    b "Bob the Potato!"
    b "Now, I don’t really appreciate you calling me a thing. You can clearly see I’m a person just like you. Well maybe not just like you. You’re somewhat strange."
    b "Don't get me wrong you look absolutely stunning today but where are your plantlike appendages?"
    return

label tugItOut:
    show bob sad
    ""
    jump touchIt

label rightaway:

    show sylvie green smile

    s "Hi there! How was class?"

    m "Good..."

    "I can't bring myself to admit that it all went in one ear and out the other."

    m "Are you going home now? Wanna walk back with me?"

    s "Sure!"

    scene bg meadow
    with fade

    "After a short while, we reach the meadows just outside the neighborhood where we both live."

    "It's a scenic view I've grown used to. Autumn is especially beautiful here."

    "When we were children, we played in these meadows a lot, so they're full of memories."

    m "Hey... Umm..."

    show sylvie green smile
    with dissolve

    "She turns to me and smiles. She looks so welcoming that I feel my nervousness melt away."

    "I'll ask her...!"

    m "Ummm... Will you..."

    m "Will you be my artist for a visual novel?"

    show sylvie green surprised

    "Silence."

    "She looks so shocked that I begin to fear the worst. But then..."

    show sylvie green smile

    menu:

        s "Sure, but what's a \"visual novel?\""

        "It's a videogame.":
            jump game

        "It's an interactive book.":
            jump book


label game:

    m "It's a kind of videogame you can play on your computer or a console."

    m "Visual novels tell a story with pictures and music."

    m "Sometimes, you also get to make choices that affect the outcome of the story."

    s "So it's like those choose-your-adventure books?"

    m "Exactly! I've got lots of different ideas that I think would work."

    m "And I thought maybe you could help me...since I know how you like to draw."

    m "It'd be hard for me to make a visual novel alone."

    show sylvie green normal

    s "Well, sure! I can try. I just hope I don't disappoint you."

    m "You know you could never disappoint me, Sylvie."

    jump marry


label book:

    $ book = True

    m "It's like an interactive book that you can read on a computer or a console."

    show sylvie green surprised

    s "Interactive?"

    m "You can make choices that lead to different events and endings in the story."

    s "So where does the \"visual\" part come in?"

    m "Visual novels have pictures and even music, sound effects, and sometimes voice acting to go along with the text."

    show sylvie green smile

    s "I see! That certainly sounds like fun. I actually used to make webcomics way back when, so I've got lots of story ideas."

    m "That's great! So...would you be interested in working with me as an artist?"

    s "I'd love to!"

    jump marry

label marry:

    scene black
    with dissolve

    "And so, we become a visual novel creating duo."

    scene bg club
    with dissolve

    "Over the years, we make lots of games and have a lot of fun making them."

    if book:

        "Our first game is based on one of Sylvie's ideas, but afterwards I get to come up with stories of my own, too."

    "We take turns coming up with stories and characters and support each other to make some great games!"

    "And one day..."

    show sylvie blue normal
    with dissolve

    s "Hey..."

    m "Yes?"

    show sylvie blue giggle

    s "Will you marry me?"

    m "What? Where did this come from?"

    show sylvie blue surprised

    s "Come on, how long have we been dating?"

    m "A while..."

    show sylvie blue smile

    s "These last few years we've been making visual novels together, spending time together, helping each other..."

    s "I've gotten to know you and care about you better than anyone else. And I think the same goes for you, right?"

    m "Sylvie..."

    show sylvie blue giggle

    s "But I know you're the indecisive type. If I held back, who knows when you'd propose?"

    show sylvie blue normal

    s "So will you marry me?"

    m "Of course I will! I've actually been meaning to propose, honest!"

    s "I know, I know."

    m "I guess... I was too worried about timing. I wanted to ask the right question at the right time."

    show sylvie blue giggle

    s "You worry too much. If only this were a visual novel and I could pick an option to give you more courage!"

    scene black
    with dissolve

    "We get married shortly after that."

    "Our visual novel duo lives on even after we're married...and I try my best to be more decisive."

    "Together, we live happily ever after even now."

    "{b}Good Ending{/b}."

    return

label later:

    "I can't get up the nerve to ask right now. With a gulp, I decide to ask her later."

    scene black
    with dissolve

    "But I'm an indecisive person."

    "I couldn't ask her that day and I end up never being able to ask her."

    "I guess I'll never know the answer to my question now..."

    "{b}Bad Ending{/b}."

    return
