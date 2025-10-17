(deffacts drinks
  ;; Spirits
  (drink (name "Añejo Tequila") (taste "earthy") (type "spirit") (spirit "tequila") (mixer "none") (alcohol-level "high"))
  (drink (name "Single Malt Scotch") (taste "smoky") (type "spirit") (spirit "whiskey") (mixer "none") (alcohol-level "high"))
  (drink (name "Bourbon Whiskey") (taste "sweet") (type "spirit") (spirit "whiskey") (mixer "none") (alcohol-level "high"))
  (drink (name "London Dry Gin") (taste "botanical") (type "spirit") (spirit "gin") (mixer "none") (alcohol-level "high"))
  
  ;; Vodka Cocktails
  (drink (name "Bloody Mary") (taste "savory") (type "cocktail") (spirit "vodka") (mixer "tomato-juice") (alcohol-level "medium"))
  (drink (name "Cosmopolitan") (taste "sweet") (type "cocktail") (spirit "vodka") (mixer "cranberry") (alcohol-level "medium"))
  (drink (name "Espresso Martini") (taste "bitter") (type "cocktail") (spirit "vodka") (mixer "coffee") (alcohol-level "medium"))
  (drink (name "Moscow Mule") (taste "refreshing") (type "cocktail") (spirit "vodka") (mixer "ginger-beer") (alcohol-level "medium"))
  
  ;; Rum Cocktails
  (drink (name "Daiquiri") (taste "sour") (type "cocktail") (spirit "rum") (mixer "lime") (alcohol-level "medium"))
  (drink (name "Mojito") (taste "refreshing") (type "cocktail") (spirit "rum") (mixer "soda") (alcohol-level "medium"))
  (drink (name "Pina Colada") (taste "sweet") (type "cocktail") (spirit "rum") (mixer "coconut") (alcohol-level "medium"))
  (drink (name "Dark and Stormy") (taste "spicy") (type "cocktail") (spirit "rum") (mixer "ginger-beer") (alcohol-level "medium"))
  
  ;; Gin Cocktails
  (drink (name "Gin and Tonic") (taste "bitter") (type "cocktail") (spirit "gin") (mixer "tonic") (alcohol-level "medium"))
  (drink (name "Negroni") (taste "bitter") (type "cocktail") (spirit "gin") (mixer "vermouth") (alcohol-level "high"))
  (drink (name "French 75") (taste "refreshing") (type "cocktail") (spirit "gin") (mixer "champagne") (alcohol-level "medium"))
  (drink (name "Aviation") (taste "floral") (type "cocktail") (spirit "gin") (mixer "violette") (alcohol-level "medium"))
  
  ;; Whiskey Cocktails
  (drink (name "Old Fashioned") (taste "strong") (type "cocktail") (spirit "whiskey") (mixer "bitters") (alcohol-level "high"))
  (drink (name "Whiskey Sour") (taste "sour") (type "cocktail") (spirit "whiskey") (mixer "lemon") (alcohol-level "medium"))
  (drink (name "Manhattan") (taste "strong") (type "cocktail") (spirit "whiskey") (mixer "vermouth") (alcohol-level "high"))
  (drink (name "Mint Julep") (taste "refreshing") (type "cocktail") (spirit "whiskey") (mixer "mint") (alcohol-level "medium"))
  
  ;; Tequila Cocktails
  (drink (name "Margarita") (taste "sour") (type "cocktail") (spirit "tequila") (mixer "lime") (alcohol-level "high"))
  (drink (name "Paloma") (taste "refreshing") (type "cocktail") (spirit "tequila") (mixer "grapefruit") (alcohol-level "medium"))
  (drink (name "Tequila Sunrise") (taste "sweet") (type "cocktail") (spirit "tequila") (mixer "orange") (alcohol-level "medium"))
  
  ;; Strong Cocktails
  (drink (name "Long Island Iced Tea") (taste "strong") (type "cocktail") (spirit "multiple") (mixer "coke") (alcohol-level "very-high"))
  (drink (name "Zombie") (taste "strong") (type "cocktail") (spirit "multiple") (mixer "fruit-juice") (alcohol-level "very-high"))
  
  ;; Beer
  (drink (name "Pale Ale") (taste "bitter") (type "beer") (spirit "none") (mixer "none") (alcohol-level "medium"))
  (drink (name "Stout") (taste "strong") (type "beer") (spirit "none") (mixer "none") (alcohol-level "medium"))
  (drink (name "Wheat Beer") (taste "refreshing") (type "beer") (spirit "none") (mixer "none") (alcohol-level "medium"))
  (drink (name "IPA") (taste "bitter") (type "beer") (spirit "none") (mixer "none") (alcohol-level "medium"))
  (drink (name "Radler") (taste "sweet") (type "beer") (spirit "none") (mixer "lemonade") (alcohol-level "low"))
  (drink (name "Shandy") (taste "refreshing") (type "beer") (spirit "none") (mixer "ginger-ale") (alcohol-level "low"))
  
  ;; Wine
  (drink (name "Wine Spritzer") (taste "refreshing") (type "wine") (spirit "wine") (mixer "soda") (alcohol-level "low"))
  (drink (name "Red Wine") (taste "strong") (type "wine") (spirit "wine") (mixer "none") (alcohol-level "medium"))
  (drink (name "White Wine") (taste "refreshing") (type "wine") (spirit "wine") (mixer "none") (alcohol-level "medium"))
  (drink (name "Rosé") (taste "sweet") (type "wine") (spirit "wine") (mixer "none") (alcohol-level "medium"))
  (drink (name "Champagne") (taste "refreshing") (type "wine") (spirit "wine") (mixer "none") (alcohol-level "medium"))
  
  ;; Non-Alcoholic
  (drink (name "Iced Tea Lemon") (taste "sweet") (type "non-alcoholic") (spirit "none") (mixer "tea-lemon") (alcohol-level "none"))
  (drink (name "Kombucha") (taste "sour") (type "non-alcoholic") (spirit "none") (mixer "fermented-tea") (alcohol-level "none"))
  (drink (name "Lemonade") (taste "sweet") (type "non-alcoholic") (spirit "none") (mixer "water-lemon") (alcohol-level "none"))
  (drink (name "Mocktail Sunrise") (taste "sweet") (type "non-alcoholic") (spirit "none") (mixer "orange") (alcohol-level "none"))
  (drink (name "Sparkling Water") (taste "refreshing") (type "non-alcoholic") (spirit "none") (mixer "none") (alcohol-level "none"))
  (drink (name "Virgin Mojito") (taste "refreshing") (type "non-alcoholic") (spirit "none") (mixer "soda-mint") (alcohol-level "none"))
  (drink (name "Ginger Beer") (taste "spicy") (type "non-alcoholic") (spirit "none") (mixer "none") (alcohol-level "none"))
  (drink (name "Cranberry Spritzer") (taste "sour") (type "non-alcoholic") (spirit "none") (mixer "soda") (alcohol-level "none"))
)

(deffacts food-items
  ;; Appetizers
  (food (name "Garlic Bread") (type "appetizer") (pairing "wine") (allergens "gluten") (taste "savory"))
  (food (name "Bruschetta") (type "appetizer") (pairing "wine") (allergens "gluten") (taste "savory"))
  (food (name "Mozzarella Sticks") (type "appetizer") (pairing "beer") (allergens "dairy,gluten") (taste "savory"))
  (food (name "Chicken Wings") (type "appetizer") (pairing "beer") (allergens "none") (taste "savory"))
  (food (name "Spring Rolls") (type "appetizer") (pairing "cocktail") (allergens "none") (taste "savory"))
  (food (name "Shrimp Cocktail") (type "appetizer") (pairing "cocktail") (allergens "shellfish") (taste "savory"))
  
  ;; Main Courses
  (food (name "Cheeseburger") (type "main") (pairing "beer") (allergens "dairy,gluten") (taste "savory"))
  (food (name "Caesar Salad") (type "main") (pairing "wine") (allergens "dairy") (taste "savory"))
  (food (name "Grilled Salmon") (type "main") (pairing "wine") (allergens "none") (taste "savory"))
  (food (name "Margherita Pizza") (type "main") (pairing "beer") (allergens "dairy,gluten") (taste "savory"))
  (food (name "Steak Frites") (type "main") (pairing "wine") (allergens "none") (taste "savory"))
  (food (name "Fish and Chips") (type "main") (pairing "beer") (allergens "gluten") (taste "savory"))
  
  ;; Bar Snacks
  (food (name "French Fries") (type "snack") (pairing "beer") (allergens "none") (taste "savory"))
  (food (name "Onion Rings") (type "snack") (pairing "beer") (allergens "gluten") (taste "savory"))
  (food (name "Mixed Nuts") (type "snack") (pairing "cocktail") (allergens "nuts") (taste "savory"))
  (food (name "Olives") (type "snack") (pairing "wine") (allergens "none") (taste "savory"))
  (food (name "Pretzel Bites") (type "snack") (pairing "beer") (allergens "gluten") (taste "savory"))
  (food (name "Popcorn") (type "snack") (pairing "cocktail") (allergens "none") (taste "savory"))
  
  ;; Desserts
  (food (name "Chocolate Cake") (type "dessert") (pairing "wine") (allergens "dairy,gluten") (taste "sweet"))
  (food (name "Cheesecake") (type "dessert") (pairing "cocktail") (allergens "dairy,gluten") (taste "sweet"))
  (food (name "Fruit Platter") (type "dessert") (pairing "wine") (allergens "none") (taste "sweet"))
  (food (name "Ice Cream") (type "dessert") (pairing "cocktail") (allergens "dairy") (taste "sweet"))
)