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

    return
