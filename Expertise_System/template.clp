(deftemplate preference
    (slot taste)      
    (slot type)       
    (slot spirit)
    (slot alcohol-level))

(deftemplate restriction
    (slot allergies)
    (slot avoiding))

(deftemplate order-details
    (slot style)      
    (slot size)       
    (slot mixer))

(deftemplate safety
    (slot driving)
    (slot wants-water)
    (slot eaten))

(deftemplate occasion
    (slot first-time)
    (slot celebrating)
    (slot mood))

(deftemplate drink
  (slot name)
  (slot taste)
  (slot type)
  (slot spirit)
  (slot mixer)
  (slot alcohol-level))

(deftemplate food
  (slot name)
  (slot type)
  (slot pairing)
  (slot allergens)
  (slot taste))

(deftemplate recommendation
  (slot type)
  (slot name)
  (slot message))