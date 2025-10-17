;; ===== CORE MATCHING RULES =====

(defrule exact-preference-match
  (preference (taste ?taste) (type ?type) (spirit ?spirit))
  (drink (name ?name) (taste ?taste) (type ?type) (spirit ?spirit))
  =>
  (assert (recommendation (type "perfect") (name ?name) (message "Perfect match for all your preferences"))))

(defrule taste-type-match
  (preference (taste ?taste) (type ?type))
  (drink (name ?name) (taste ?taste) (type ?type))
  =>
  (assert (recommendation (type "great") (name ?name) (message "Great match for taste and type"))))

(defrule type-spirit-match
  (preference (type ?type) (spirit ?spirit))
  (drink (name ?name) (type ?type) (spirit ?spirit))
  =>
  (assert (recommendation (type "good") (name ?name) (message "Good match for type and spirit"))))

(defrule alcohol-level-match
  (preference (alcohol-level ?level))
  (drink (name ?name) (alcohol-level ?level))
  =>
  (assert (recommendation (type "strength") (name ?name) (message "Matches your preferred alcohol strength"))))

;; ===== SAFETY & RESPONSIBILITY RULES =====

(defrule non-alcoholic-for-drivers
  (safety (driving "yes"))
  (drink (name ?name) (alcohol-level "none"))
  =>
  (assert (recommendation (type "safe") (name ?name) (message "Non-alcoholic - safe for driving"))))

(defrule block-alcoholic-for-drivers
  (safety (driving "yes"))
  (drink (name ?name) (alcohol-level ?level&~"none"))
  ?rec <- (recommendation (name ?name))
  =>
  (retract ?rec))

(defrule recommend-water-with-drinks
  (safety (wants-water "yes"))
  =>
  (assert (recommendation (type "water") (name "Sparkling Water") (message "Complimentary water with your drink"))))

;; ===== DIETARY RESTRICTION RULES =====

(defrule filter-sugar-drinks
  (restriction (avoiding "sugar"))
  (drink (name ?name) (taste "sweet"))
  ?rec <- (recommendation (name ?name))
  =>
  (retract ?rec)
  (assert (recommendation (type "filtered") (name ?name) (message "Filtered out - contains sugar"))))

(defrule filter-sweet-foods-when-avoiding-sugar
  (restriction (avoiding "sugar"))
  (food (name ?name) (taste "sweet"))
  ?rec <- (recommendation (name ?name))
  =>
  (retract ?rec)
  (assert (recommendation (type "filtered") (name ?name) (message "Filtered out - contains sugar"))))

(defrule filter-gluten-allergies
  (restriction (allergies "gluten"))
  (drink (name ?name) (mixer ?mixer))
  (test (or (eq ?mixer "beer") (eq ?mixer "wheat")))
  ?rec <- (recommendation (name ?name))
  =>
  (retract ?rec)
  (assert (recommendation (type "filtered") (name ?name) (message "Filtered out due to gluten allergy"))))

(defrule filter-dairy-allergies
  (restriction (allergies "dairy"))
  (drink (name ?name) (mixer ?mixer))
  (test (or (eq ?mixer "cream") (eq ?mixer "milk")))
  ?rec <- (recommendation (name ?name))
  =>
  (retract ?rec)
  (assert (recommendation (type "filtered") (name ?name) (message "Filtered out due to dairy allergy"))))

(defrule suggest-allergy-safe
  (restriction (allergies ?allergy&~"none"))
  (drink (name ?name) (mixer ?mixer))
  (test (and (neq ?mixer "beer") (neq ?mixer "wheat") (neq ?mixer "cream") (neq ?mixer "milk")))
  =>
  (assert (recommendation (type "allergy-safe") (name ?name) (message "Safe for your allergies"))))

(defrule sugar-free-recommendations
  (restriction (avoiding "sugar"))
  (drink (name ?name) (taste ?taste))
  (test (neq ?taste "sweet"))
  =>
  (assert (recommendation (type "sugar-free") (name ?name) (message "Low-sugar option"))))

(defrule sugar-conflict-advice
  (restriction (avoiding "sugar"))
  (preference (taste "sweet"))
  (safety (eaten "yes"))
  (not (recommendation (name "Sugar-Free Food Options")))
  =>
  (assert (recommendation (type "advice") (name "Sugar-Free Food Options") 
          (message "Since you're avoiding sugar but like sweet tastes, try savory options like mixed nuts, olives, or popcorn"))))

;; ===== OCCASION & MOOD RULES =====

(defrule celebration-drinks
  (occasion (celebrating "yes"))
  (drink (name ?name) (alcohol-level ?level))
  (test (or (eq ?level "high") (eq ?level "medium")))
  =>
  (assert (recommendation (type "celebration") (name ?name) (message "Perfect for celebrating!"))))

(defrule first-time-specials
  (occasion (first-time "yes"))
  (drink (name ?name) (type "cocktail"))
  =>
  (assert (recommendation (type "welcome") (name ?name) (message "Great choice for first-time visitors"))))

(defrule mood-based-recommendations
  (occasion (mood "great"))
  (drink (name ?name) (alcohol-level ?level))
  (test (or (eq ?level "medium") (eq ?level "high")))
  =>
  (assert (recommendation (type "mood-match") (name ?name) (message "Perfect for your great mood!"))))

(defrule comfort-drinks
  (occasion (mood "could-be-better"))
  (drink (name ?name) (taste ?taste))
  (test (or (eq ?taste "sweet") (eq ?taste "refreshing")))
  =>
  (assert (recommendation (type "comfort") (name ?name) (message "This might cheer you up"))))

;; ===== SERVING PREFERENCE RULES =====

(defrule tall-refreshing-drinks
  (order-details (size "tall"))
  (drink (name ?name) (taste "refreshing"))
  =>
  (assert (recommendation (type "tall") (name ?name) (message "Tall and refreshing"))))

(defrule strong-short-drinks
  (order-details (size "short"))
  (drink (name ?name) (alcohol-level ?level))
  (test (or (eq ?level "high") (eq ?level "very-high")))
  =>
  (assert (recommendation (type "strong") (name ?name) (message "Short and strong"))))

(defrule mixer-preference-match
  (order-details (mixer ?preferred-mixer&~"any"))
  (drink (name ?name) (mixer ?preferred-mixer))
  =>
  (assert (recommendation (type "mixer-match") (name ?name) (message "Uses your preferred mixer"))))

;; ===== FOOD PAIRING RULES =====

(defrule recommend-food-with-drinks
  (safety (eaten "yes"))
  (food (name ?food) (pairing ?pairing))
  (drink (name ?drink) (type ?pairing))
  =>
  (assert (recommendation (type "food-pairing") (name ?food) (message "Pairs well with your drinks"))))

(defrule beer-with-food
  (preference (type "beer"))
  (food (name ?food) (pairing "beer"))
  =>
  (assert (recommendation (type "food-pairing") (name ?food) (message "Great with beer"))))

(defrule wine-with-food
  (preference (type "wine"))
  (food (name ?food) (pairing "wine"))
  =>
  (assert (recommendation (type "food-pairing") (name ?food) (message "Perfect with wine"))))

(defrule cocktail-appetizers
  (preference (type "cocktail"))
  (food (name ?food) (pairing "cocktail"))
  =>
  (assert (recommendation (type "food-pairing") (name ?food) (message "Excellent cocktail appetizer"))))

;; ===== POPULAR & SEASONAL RULES =====

(defrule popular-cocktails
  (preference (type "cocktail"))
  (drink (name ?name) (type "cocktail"))
  =>
  (assert (recommendation (type "popular") (name ?name) (message "Popular cocktail choice"))))

(defrule classic-drinks
  (order-details (style "classic"))
  (drink (name ?name) (type ?type))
  (test (or (eq ?type "cocktail") (eq ?type "spirit")))
  =>
  (assert (recommendation (type "classic") (name ?name) (message "Classic choice"))))

;; ===== FALLBACK & DISCOVERY RULES =====

(defrule refreshing-fallback
  (preference (taste "refreshing"))
  (drink (name ?name) (taste "refreshing"))
  =>
  (assert (recommendation (type "refreshing") (name ?name) (message "Refreshing choice"))))

(defrule sweet-fallback
  (preference (taste "sweet"))
  (drink (name ?name) (taste "sweet"))
  =>
  (assert (recommendation (type "sweet") (name ?name) (message "Sweet and enjoyable"))))

(defrule spirit-forward-fallback
  (preference (taste "strong"))
  (drink (name ?name) (alcohol-level ?level))
  (test (or (eq ?level "high") (eq ?level "very-high")))
  =>
  (assert (recommendation (type "strong") (name ?name) (message "Strong and spirit-forward"))))

(defrule discovery-new-drinks
  (order-details (style "new"))
  (drink (name ?name) (type "cocktail"))
  =>
  (assert (recommendation (type "discovery") (name ?name) (message "Try something new!"))))

;; ===== FINAL PRIORITIZATION RULES =====

(defrule remove-duplicate-recommendations
  ?rec1 <- (recommendation (name ?name) (type ?type1))
  ?rec2 <- (recommendation (name ?name) (type ?type2))
  (test (neq ?rec1 ?rec2))
  =>
  (retract ?rec2))

(defrule prioritize-perfect-matches
  ?rec1 <- (recommendation (type "perfect"))
  ?rec2 <- (recommendation (type ?type&~"perfect"))
  =>
  (retract ?rec2))