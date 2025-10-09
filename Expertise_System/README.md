# Bartender Expertise System using CLIPSPY (Python + CLIPS)

This project demonstrates how to build a simple **Bartender Expertise System** using **CLIPSPY** and **CustomTkinter**,

The system asks customers bartender-style interview questions, **asserts facts** based on their answers, and uses **rules** to recommend drinks, check safety, and make the interaction feel personalized.


- Bautista, John Francis
- Jamila, Jessa Mae

---

## Requirements
- CLIPSPY
- CustomTkinter
---

## Interview Question

The system is based on a structured bartender interview guide with six sections:

### 1. Getting to Know Preferences
- What kind of drinks do you usually like?  
- Do you prefer something **sweet, sour, bitter, or strong**?  
- Are you in the mood for a **cocktail, beer, or something non-alcoholic**?  
- Do you have a **favorite spirit**? (vodka, rum, whiskey, gin)

---

### 2. Recommendation & Suggestions
- Would you like me to recommend a **popular cocktail**?  
- Are you interested in trying something **classic** or something **new**?  
- Do you want something **light or strong** tonight?

---

### 3. Checking for Restrictions
- Any **allergies or dietary restrictions** I should know about?  
- Are you avoiding anything like **gluten or sugar**?

---

### 4. Order Clarifications
- Would you like that **on the rocks or straight up**?  
- Would you prefer a **tall drink or something shorter and stronger**?  
- What kind of **mixer** do you prefer? (soda, tonic, juice)

---

### 5. Safety & Responsibility
- Are you **driving tonight**?  
- Would you like some **water or a snack** with your drink?  
- Have you been drinking here for a while? Can I get you **something to eat**?

---

### 6. Casual & Friendly Engagement
- Is this your **first time here**?  
- Are you **celebrating anything special tonight**?  
- How's your **night going so far**?

---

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