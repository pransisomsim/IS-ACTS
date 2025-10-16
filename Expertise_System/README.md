# Bartender Expertise System using CLIPSPY (Python + CLIPS)

This project demonstrates how to build a simple **Bartender Expertise System** using **CLIPSPY** and **CustomTkinter**,

The system asks customers bartender-style interview questions, **asserts facts** based on their answers, and uses **rules** to recommend drinks, check safety, and make the interaction feel personalized.

- **Bautista, John Francis**  
- **Jamila, Jessa Mae**

## Requirements
- CLIPSPY
- CustomTkinter
---

# Bartender Expertise — Interview Questions

> **Goal**: Assess how the bartender identifies and tailors drinks to customer preferences.

- How do you usually begin a conversation to figure out what kind of drink a guest might enjoy?  
- What questions help you learn about their flavor preferences (e.g., sweet, sour, bitter, strong)?  
- How would you assist a guest who’s unsure whether they want a cocktail, beer, or a non-alcoholic drink?  


> **Goal**: Check the bartender’s knowledge, creativity, and ability to make suggestions.

- How would you guide a first-time cocktail drinker in choosing a drink?  
- Can you give an example of how you’d offer both a classic and a creative option?  
- How do you adapt your recommendations depending on the time of day or the atmosphere (e.g., brunch vs. late night)?  


> **Goal**: Ensure safety and respect for dietary or allergy restrictions.

- What questions do you typically ask to check for allergies or dietary needs?  
- How do you explain ingredients clearly if a customer isn’t sure what’s in the drink?  
- Can you describe how you’d modify a recipe to accommodate a dietary restriction?  


> **Goal**: Verify attention to detail and customer satisfaction.

- How do you clarify whether a guest wants their drink neat, on the rocks, or otherwise?  
- What follow-up questions help you get vague orders (e.g., “Just give me a whiskey”) right?  
- How do you confirm or repeat orders to avoid mistakes during busy shifts?  


> **Goal**: Evaluate responsible serving behavior.

- How do you assess whether a guest may be driving or has had too much to drink?  
- In what situations would you offer water or food as part of responsible service?  
- How would you politely refuse service if you believe someone is intoxicated?  


> **Goal**: See how they build rapport and create a welcoming atmosphere.

- How do you make a first-time guest feel comfortable at the bar?  
- What kinds of casual questions do you ask to start conversations with customers?  
- How do you respond when a guest mentions they’re celebrating something special?  


## Steps to Build the Expert System

```bash
env.build("""
(deftemplate preference
    (slot taste)      ; sweet / sour / bitter / strong
    (slot type)       ; cocktail / beer / non-alcoholic
    (slot spirit))    ; vodka / rum / whiskey / gin

(deftemplate restriction
    (slot allergies)
    (slot avoiding))

(deftemplate order-details
    (slot style)      ; on-the-rocks / straight-up
    (slot size)       ; tall / short
    (slot mixer))     ; soda / tonic / juice

(deftemplate safety
    (slot driving)
    (slot wants-water)
    (slot eaten))

(deftemplate occasion
    (slot first-time)
    (slot celebrating)
    (slot mood))
""")

env.build("""
(defrule recommend-mojito
    (preference (taste sweet) (type cocktail) (spirit rum))
    (restriction (allergies none))
    =>
    (printout t " I recommend a Mojito — sweet, refreshing, and rum-based!" crlf))
""")

env.build("""
(defrule recommend-whiskey-sour
    (preference (taste sour) (type cocktail) (spirit whiskey))
    =>
    (printout t " A Whiskey Sour might be perfect for you!" crlf))
""")

env.build("""
(defrule offer-driver-water
    (safety (driving yes))
    =>
    (printout t " Since you're driving, let me offer you a mocktail or some water." crlf))
""")