import customtkinter as ctk
import clips
from tkinter import scrolledtext
import threading

class DrinkExpertSystem:
    def __init__(self):
        self.env = None
        self.setup_environment()
        
    def setup_environment(self):
        try:
            self.env = clips.Environment()
            self.env.load('template.clp')
            self.env.load('rules/facts.clp')
            self.env.load('rules/recommend.clp')
            self.env.reset()
            return True
        except clips.CLIPSError as e:
            print(f"Error loading CLIPS: {e}")
            return False

class DrinkExpertApp:
    def __init__(self):
        self.expert_system = DrinkExpertSystem()
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.root = ctk.CTk()
        self.root.title("Drink Recommendation Expert System")
        self.root.geometry("1200x800")
        
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.setup_tabs()
        
    def setup_tabs(self):
        self.tab_view = ctk.CTkTabview(self.main_frame)
        self.tab_view.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.tab_view.add("Drink Recommender")
        self.tab_view.add("Drink Database")
        
        self.setup_recommender_tab()
        self.setup_database_tab()
        
    def setup_recommender_tab(self):
        tab = self.tab_view.tab("Drink Recommender")
        
        # Main container with two rows: form and results
        main_container = ctk.CTkFrame(tab)
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure grid weights for main container
        main_container.grid_rowconfigure(0, weight=1)  # Form row
        main_container.grid_rowconfigure(1, weight=1)  # Results row
        main_container.grid_columnconfigure(0, weight=1)
        
        # Row 1: Title and Scrollable Form
        form_frame = ctk.CTkFrame(main_container)
        form_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        title_label = ctk.CTkLabel(form_frame, text="Find Your Perfect Drink", 
                                font=ctk.CTkFont(size=20, weight="bold"))
        title_label.pack(pady=10)
        
        # Create scrollable frame for all the questions
        scroll_frame = ctk.CTkScrollableFrame(form_frame, height=400)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Section 1: Getting to Know Preferences
        section1_frame = ctk.CTkFrame(scroll_frame)
        section1_frame.pack(fill="x", pady=10)
        
        section1_label = ctk.CTkLabel(section1_frame, text="🎯 Getting to Know Your Preferences", 
                                    font=ctk.CTkFont(weight="bold"))
        section1_label.pack(pady=5)
        
        # Taste preference
        taste_frame = ctk.CTkFrame(section1_frame)
        taste_frame.pack(fill="x", padx=10, pady=5)
        
        taste_label = ctk.CTkLabel(taste_frame, text="What taste do you prefer?")
        taste_label.pack(side="left", padx=10, pady=5)
        
        self.taste_var = ctk.StringVar(value="sweet")
        taste_combo = ctk.CTkComboBox(taste_frame, 
                                    values=["sweet", "sour", "bitter", "strong", "refreshing", "savory"],
                                    variable=self.taste_var)
        taste_combo.pack(side="right", padx=10, pady=5)
        
        # Drink type
        type_frame = ctk.CTkFrame(section1_frame)
        type_frame.pack(fill="x", padx=10, pady=5)
        
        type_label = ctk.CTkLabel(type_frame, text="What type of drink?")
        type_label.pack(side="left", padx=10, pady=5)
        
        self.type_var = ctk.StringVar(value="cocktail")
        type_combo = ctk.CTkComboBox(type_frame,
                                values=["cocktail", "beer", "spirit", "non-alcoholic", "wine"],
                                variable=self.type_var)
        type_combo.pack(side="right", padx=10, pady=5)
        
        # Spirit preference
        spirit_frame = ctk.CTkFrame(section1_frame)
        spirit_frame.pack(fill="x", padx=10, pady=5)
        
        spirit_label = ctk.CTkLabel(spirit_frame, text="Preferred spirit?")
        spirit_label.pack(side="left", padx=10, pady=5)
        
        self.spirit_var = ctk.StringVar(value="none")
        spirit_combo = ctk.CTkComboBox(spirit_frame,
                                    values=["none", "vodka", "rum", "whiskey", "gin", "tequila", "wine", "multiple"],
                                    variable=self.spirit_var)
        spirit_combo.pack(side="right", padx=10, pady=5)
        
        # Alcohol level
        alcohol_frame = ctk.CTkFrame(section1_frame)
        alcohol_frame.pack(fill="x", padx=10, pady=5)
        
        alcohol_label = ctk.CTkLabel(alcohol_frame, text="Alcohol strength?")
        alcohol_label.pack(side="left", padx=10, pady=5)
        
        self.alcohol_var = ctk.StringVar(value="medium")
        alcohol_combo = ctk.CTkComboBox(alcohol_frame,
                                    values=["none", "low", "medium", "high", "very-high"],
                                    variable=self.alcohol_var)
        alcohol_combo.pack(side="right", padx=10, pady=5)
        
        # Section 2: Recommendation & Suggestions
        # section2_frame = ctk.CTkFrame(scroll_frame)
        # section2_frame.pack(fill="x", pady=10)
        
        # section2_label = ctk.CTkLabel(section2_frame, text="💡 Recommendation Preferences", 
        #                             font=ctk.CTkFont(weight="bold"))
        # section2_label.pack(pady=5)
        
        # # Popular cocktail
        # popular_frame = ctk.CTkFrame(section2_frame)
        # popular_frame.pack(fill="x", padx=10, pady=5)
        
        # self.popular_var = ctk.BooleanVar()
        # popular_check = ctk.CTkCheckBox(popular_frame, text="Recommend popular cocktails", variable=self.popular_var)
        # popular_check.pack(side="left", padx=10, pady=5)
        
        # # Drink style preference
        # style_frame = ctk.CTkFrame(section2_frame)
        # style_frame.pack(fill="x", padx=10, pady=5)
        
        # style_label = ctk.CTkLabel(style_frame, text="Drink style preference:")
        # style_label.pack(side="left", padx=10, pady=5)
        
        # self.style_var = ctk.StringVar(value="classic")
        # style_combo = ctk.CTkComboBox(style_frame,
        #                             values=["classic", "new", "either"],
        #                             variable=self.style_var)
        # style_combo.pack(side="right", padx=10, pady=5)
        
        # Section 3: Checking for Restrictions
        section3_frame = ctk.CTkFrame(scroll_frame)
        section3_frame.pack(fill="x", pady=10)
        
        section3_label = ctk.CTkLabel(section3_frame, text="🚫 Dietary Restrictions", 
                                    font=ctk.CTkFont(weight="bold"))
        section3_label.pack(pady=5)
        
        # Allergies
        allergies_frame = ctk.CTkFrame(section3_frame)
        allergies_frame.pack(fill="x", padx=10, pady=5)
        
        allergies_label = ctk.CTkLabel(allergies_frame, text="Any allergies?")
        allergies_label.pack(side="left", padx=10, pady=5)
        
        self.allergies_var = ctk.StringVar(value="none")
        allergies_combo = ctk.CTkComboBox(allergies_frame,
                                        values=["none", "gluten", "dairy", "nuts", "sulfites"],
                                        variable=self.allergies_var)
        allergies_combo.pack(side="right", padx=10, pady=5)
        
        # Avoiding
        avoiding_frame = ctk.CTkFrame(section3_frame)
        avoiding_frame.pack(fill="x", padx=10, pady=5)
        
        avoiding_label = ctk.CTkLabel(avoiding_frame, text="Avoiding anything?")
        avoiding_label.pack(side="left", padx=10, pady=5)
        
        self.avoiding_var = ctk.StringVar(value="none")
        avoiding_combo = ctk.CTkComboBox(avoiding_frame,
                                    values=["none", "sugar", "gluten", "artificial-sweeteners"],
                                    variable=self.avoiding_var)
        avoiding_combo.pack(side="right", padx=10, pady=5)
        
        # Section 4: Order Clarifications
        section4_frame = ctk.CTkFrame(scroll_frame)
        section4_frame.pack(fill="x", pady=10)
        
        section4_label = ctk.CTkLabel(section4_frame, text="🥃 Serving Preferences", 
                                    font=ctk.CTkFont(weight="bold"))
        section4_label.pack(pady=5)
        
        # Serving style
        serving_frame = ctk.CTkFrame(section4_frame)
        serving_frame.pack(fill="x", padx=10, pady=5)
        
        serving_label = ctk.CTkLabel(serving_frame, text="Serving style:")
        serving_label.pack(side="left", padx=10, pady=5)
        
        self.serving_var = ctk.StringVar(value="rocks")
        serving_combo = ctk.CTkComboBox(serving_frame,
                                    values=["rocks", "straight-up", "neat", "either"],
                                    variable=self.serving_var)
        serving_combo.pack(side="right", padx=10, pady=5)
        
        # Drink size
        size_frame = ctk.CTkFrame(section4_frame)
        size_frame.pack(fill="x", padx=10, pady=5)
        
        size_label = ctk.CTkLabel(size_frame, text="Drink size:")
        size_label.pack(side="left", padx=10, pady=5)
        
        self.size_var = ctk.StringVar(value="standard")
        size_combo = ctk.CTkComboBox(size_frame,
                                values=["tall", "short", "standard"],
                                variable=self.size_var)
        size_combo.pack(side="right", padx=10, pady=5)
        
        # Mixer preference
        mixer_frame = ctk.CTkFrame(section4_frame)
        mixer_frame.pack(fill="x", padx=10, pady=5)
        
        mixer_label = ctk.CTkLabel(mixer_frame, text="Mixer preference:")
        mixer_label.pack(side="left", padx=10, pady=5)
        
        self.mixer_var = ctk.StringVar(value="any")
        mixer_combo = ctk.CTkComboBox(mixer_frame,
                                    values=["any", "soda", "tonic", "juice", "none"],
                                    variable=self.mixer_var)
        mixer_combo.pack(side="right", padx=10, pady=5)
        
        # Section 5: Safety & Responsibility
        section5_frame = ctk.CTkFrame(scroll_frame)
        section5_frame.pack(fill="x", pady=10)
        
        section5_label = ctk.CTkLabel(section5_frame, text="🚗 Safety & Responsibility", 
                                    font=ctk.CTkFont(weight="bold"))
        section5_label.pack(pady=5)
        
        # Driving
        driving_frame = ctk.CTkFrame(section5_frame)
        driving_frame.pack(fill="x", padx=10, pady=5)
        
        self.driving_var = ctk.BooleanVar()
        driving_check = ctk.CTkCheckBox(driving_frame, text="I am driving tonight", variable=self.driving_var)
        driving_check.pack(side="left", padx=10, pady=5)
        
        # Water and food
        safety_frame = ctk.CTkFrame(section5_frame)
        safety_frame.pack(fill="x", padx=10, pady=5)
        
        self.water_var = ctk.BooleanVar()
        water_check = ctk.CTkCheckBox(safety_frame, text="I'd like water with my drink", variable=self.water_var)
        water_check.pack(side="left", padx=10, pady=5)
        
        self.food_var = ctk.BooleanVar()
        food_check = ctk.CTkCheckBox(safety_frame, text="I'd like some food", variable=self.food_var)
        food_check.pack(side="left", padx=10, pady=5)
        
        # Section 6: Casual & Friendly Engagement
        section6_frame = ctk.CTkFrame(scroll_frame)
        section6_frame.pack(fill="x", pady=10)
        
        section6_label = ctk.CTkLabel(section6_frame, text="🎉 Casual Questions", 
                                    font=ctk.CTkFont(weight="bold"))
        section6_label.pack(pady=5)
        
        # First time
        first_time_frame = ctk.CTkFrame(section6_frame)
        first_time_frame.pack(fill="x", padx=10, pady=5)
        
        self.first_time_var = ctk.BooleanVar()
        first_time_check = ctk.CTkCheckBox(first_time_frame, text="First time here", variable=self.first_time_var)
        first_time_check.pack(side="left", padx=10, pady=5)
        
        # Celebrating
        celebrating_frame = ctk.CTkFrame(section6_frame)
        celebrating_frame.pack(fill="x", padx=10, pady=5)
        
        self.celebrating_var = ctk.BooleanVar()
        celebrating_check = ctk.CTkCheckBox(celebrating_frame, text="Celebrating something special", variable=self.celebrating_var)
        celebrating_check.pack(side="left", padx=10, pady=5)
        
        # Mood
        mood_frame = ctk.CTkFrame(section6_frame)
        mood_frame.pack(fill="x", padx=10, pady=5)
        
        mood_label = ctk.CTkLabel(mood_frame, text="How's your night going?")
        mood_label.pack(side="left", padx=10, pady=5)
        
        self.mood_var = ctk.StringVar(value="good")
        mood_combo = ctk.CTkComboBox(mood_frame,
                                values=["great", "good", "okay", "could-be-better"],
                                variable=self.mood_var)
        mood_combo.pack(side="right", padx=10, pady=5)
        
        # Recommendation button
        recommend_btn = ctk.CTkButton(scroll_frame, text="Get Drink Recommendations", 
                                    command=self.get_recommendations,
                                    font=ctk.CTkFont(weight="bold", size=14))
        recommend_btn.pack(pady=20)
        
        # Row 2: Results Area (separate row)
        results_frame = ctk.CTkFrame(main_container)
        results_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        
        results_label = ctk.CTkLabel(results_frame, text="🎯 Drink Recommendations", 
                                font=ctk.CTkFont(weight="bold", size=16))
        results_label.pack(pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=15, 
                                                    font=("Consolas", 10),
                                                    bg="#2b2b2b", fg="white",
                                                    insertbackground="white")
        self.results_text.pack(fill="both", expand=True, padx=20, pady=10)
        
    def setup_database_tab(self):
        tab = self.tab_view.tab("Drink Database")
        
        title_label = ctk.CTkLabel(tab, text="Drink Database", 
                                 font=ctk.CTkFont(size=20, weight="bold"))
        title_label.pack(pady=10)
        
        refresh_btn = ctk.CTkButton(tab, text="Refresh Database", 
                                  command=self.refresh_database)
        refresh_btn.pack(pady=10)
        
        self.database_text = scrolledtext.ScrolledText(tab, height=25,
                                                     font=("Consolas", 9),
                                                     bg="#2b2b2b", fg="white",
                                                     insertbackground="white")
        self.database_text.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.refresh_database()
        
    def get_recommendations(self):
        if not self.expert_system.env:
            self.show_error("Expert system not initialized!")
            return
            
        self.results_text.delete(1.0, "end")
        self.results_text.insert("end", "Processing your preferences...\n")
        
        taste = self.taste_var.get()
        drink_type = self.type_var.get()
        spirit = self.spirit_var.get()
        alcohol_level = self.alcohol_var.get()
        driving = self.driving_var.get()
        # popular = self.popular_var.get()
        # style = self.style_var.get()
        allergies = self.allergies_var.get()
        avoiding = self.avoiding_var.get()
        serving = self.serving_var.get()
        size = self.size_var.get()
        mixer = self.mixer_var.get()
        water = self.water_var.get()
        food = self.food_var.get()
        first_time = self.first_time_var.get()
        celebrating = self.celebrating_var.get()
        mood = self.mood_var.get()
        
        self.expert_system.setup_environment()
        env = self.expert_system.env
        
        env.assert_string(f'(preference (taste "{taste}") (type "{drink_type}") (spirit "{spirit}") (alcohol-level "{alcohol_level}"))')
        
        if allergies != "none":
            env.assert_string(f'(restriction (allergies "{allergies}") (avoiding "{avoiding}"))')
        
        env.assert_string(f'(order-details (style "{serving}") (size "{size}") (mixer "{mixer}"))')
        
        env.assert_string(f'(safety (driving "{"yes" if driving else "no"}") (wants-water "{"yes" if water else "no"}") (eaten "{"yes" if food else "no"}"))')
        
        env.assert_string(f'(occasion (first-time "{"yes" if first_time else "no"}") (celebrating "{"yes" if celebrating else "no"}") (mood "{mood}"))')
        
        personalized_msg = "Based on your preferences:"
        if driving:
            personalized_msg += " 🚗 (Driving)"
        if allergies != "none":
            personalized_msg += f" 🚫 (Allergy: {allergies})"
        if celebrating:
            personalized_msg += " 🎉 (Celebrating)"
        if first_time:
            personalized_msg += " 👋 (First time)"
            
        self.results_text.insert("end", f"{personalized_msg}\n\n")
        
        thread = threading.Thread(target=self.run_inference, args=(env, driving))
        thread.daemon = True
        thread.start()


    def run_inference(self, env, is_driving):
        try:
            env.run()
            
            recommendations = []
            
            for fact in env.facts():
                if hasattr(fact, 'template') and fact.template:
                    if fact.template.name == 'recommendation':
                        try:
                            rec_type = fact['type']
                            name = fact['name']
                            message = fact['message']
                            recommendations.append({
                                'type': rec_type,
                                'name': name,
                                'message': message
                            })
                        except:
                            continue
            
            if not recommendations:
                recommendations = self.get_fallback_recommendations(env, is_driving)
            
            self.root.after(0, self.display_recommendations, recommendations, is_driving)
            
        except Exception as e:
            self.root.after(0, self.show_error, f"Error during inference: {e}")

    def get_fallback_recommendations(self, env, is_driving):
        recommendations = []
        
        user_taste = None
        user_type = None
        user_spirit = None
        user_alcohol = None
        
        for fact in env.facts():
            if hasattr(fact, 'template') and fact.template and fact.template.name == 'preference':
                try:
                    user_taste = fact['taste']
                    user_type = fact['type']
                    user_spirit = fact['spirit']
                    user_alcohol = fact['alcohol-level']
                except:
                    pass
        
        for fact in env.facts():
            if hasattr(fact, 'template') and fact.template and fact.template.name == 'drink':
                try:
                    name = fact['name']
                    drink_taste = fact['taste']
                    drink_type = fact['type']
                    drink_spirit = fact['spirit']
                    drink_alcohol = fact['alcohol-level']
                    
                    if user_alcohol != "none" and drink_alcohol != user_alcohol:
                        continue
                    
                    if is_driving and drink_alcohol != "none":
                        continue
                    
                    match_score = 0
                    match_reasons = []
                    
                    if drink_taste == user_taste:
                        match_score += 1
                        match_reasons.append("taste")
                    if drink_type == user_type:
                        match_score += 1
                        match_reasons.append("type")
                    if drink_spirit == user_spirit:
                        match_score += 1
                        match_reasons.append("spirit")
                    if drink_alcohol == user_alcohol:
                        match_score += 1
                        match_reasons.append("alcohol level")
                    
                    if match_score >= 2:
                        if match_score == 4:
                            rec_type = "perfect"
                        elif match_score == 3:
                            rec_type = "great"
                        else:
                            rec_type = "good"
                        
                        reasons = ", ".join(match_reasons)
                        recommendations.append({
                            'type': rec_type,
                            'name': name,
                            'message': f"matches your {reasons}"
                        })
                        
                except:
                    continue
        
        return recommendations

    def display_recommendations(self, recommendations, is_driving):
        self.results_text.delete(1.0, "end")
        
        if is_driving:
            self.results_text.insert("end", "🚗 SAFETY MODE: You're driving - only non-alcoholic drinks\n\n")
        
        if not recommendations:
            self.results_text.insert("end", "No recommendations found. Try adjusting your preferences.\n")
            return
            
        self.results_text.insert("end", "🎯 DRINK RECOMMENDATIONS\n")
        self.results_text.insert("end", "=" * 50 + "\n\n")
        
        for rec in recommendations:
            rec_type = rec['type'].upper()
            name = rec['name']
            message = rec['message']
            
            if rec_type == "PERFECT":
                self.results_text.insert("end", f"🎯 PERFECT MATCH: {name}\n")
            elif rec_type == "GREAT":
                self.results_text.insert("end", f"👍 GREAT MATCH: {name}\n")
            elif rec_type == "GOOD":
                self.results_text.insert("end", f"✅ GOOD MATCH: {name}\n")
            elif rec_type == "SAFE":
                self.results_text.insert("end", f"🚗 SAFE CHOICE: {name}\n")
            else:
                self.results_text.insert("end", f"💡 {rec_type}: {name}\n")
            
            self.results_text.insert("end", f"   {message}\n\n")

    def refresh_database(self):
        if not self.expert_system.env:
            self.show_error("Expert system not initialized!")
            return
            
        self.expert_system.setup_environment()
        env = self.expert_system.env
        
        self.database_text.delete(1.0, "end")
        
        drinks_by_category = {}
        
        for fact in env.facts():
            if hasattr(fact, 'template') and fact.template and fact.template.name == 'drink':
                try:
                    name = fact['name']
                    drink_type = fact['type']
                    taste = fact['taste']
                    spirit = fact['spirit']
                    alcohol = fact['alcohol-level']
                    mixer = fact['mixer']
                    
                    if drink_type not in drinks_by_category:
                        drinks_by_category[drink_type] = []
                    
                    drinks_by_category[drink_type].append({
                        'name': name,
                        'taste': taste,
                        'spirit': spirit,
                        'alcohol': alcohol,
                        'mixer': mixer
                    })
                except:
                    continue
        
        total_drinks = 0
        for category, drinks in drinks_by_category.items():
            total_drinks += len(drinks)
            self.database_text.insert("end", f"\n{category.upper()} ({len(drinks)} drinks)\n", "category")
            self.database_text.insert("end", "="*50 + "\n")
            
            for drink in drinks:
                self.database_text.insert("end", f"• {drink['name']}\n")
                self.database_text.insert("end", f"  Taste: {drink['taste']}\n")
                self.database_text.insert("end", f"  Spirit: {drink['spirit']}\n")
                self.database_text.insert("end", f"  Alcohol: {drink['alcohol']}\n")
                if drink['mixer'] != "none":
                    self.database_text.insert("end", f"  Mixer: {drink['mixer']}\n")
                self.database_text.insert("end", "\n")
        
        self.database_text.insert("1.0", f"DRINK DATABASE - Total: {total_drinks} drinks\n\n", "title")
        
        self.database_text.tag_configure("title", foreground="#4cc9f0", font=("Consolas", 12, "bold"))
        self.database_text.tag_configure("category", foreground="#f72585", font=("Consolas", 11, "bold"))
        
    def show_error(self, message):
        self.results_text.delete(1.0, "end")
        self.results_text.insert("end", f"❌ Error: {message}\n")
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = DrinkExpertApp()
    app.run()