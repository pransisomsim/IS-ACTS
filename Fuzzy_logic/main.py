import customtkinter as ctk
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
import os

class Fuzzifier:

    @staticmethod
    def fuzzify(irridiance: int, temperature: int, humidity: int, wind_speed: int) -> dict:
    
        __fuzzy_values = {}
        if irridiance < 200: __fuzzy_values['irradiance'] = 'Low'
        elif 200 <= irridiance < 600: __fuzzy_values['irradiance'] = 'Medium'
        else: __fuzzy_values['irradiance'] = "High"

        if temperature < 15: __fuzzy_values['temperature'] = 'Cold'
        elif 15 <= temperature < 30: __fuzzy_values['temperature'] = 'Moderate'
        else: __fuzzy_values['temperature'] = 'Hot'

        if humidity < 30: __fuzzy_values['humidity'] = 'Dry'
        elif 30 <= humidity < 70: __fuzzy_values['humidity'] = "Normal"
        else: __fuzzy_values['humidity'] = 'Humid'

        if wind_speed < 2: __fuzzy_values["wind"] = "Calm"
        elif 2 <= wind_speed < 6: __fuzzy_values["wind"] = "Breezy"
        else: __fuzzy_values["wind"] = "Windy"

        return __fuzzy_values
    
    @staticmethod
    def inference(__fuzzy_values: dict) -> str:
        if not __fuzzy_values: return

        __irr = __fuzzy_values["irradiance"]
        __temp = __fuzzy_values["temperature"]
        __hum = __fuzzy_values["humidity"]
        __wind = __fuzzy_values["wind"]

        if __irr == "High" and __temp == "Moderate" and __hum == "Normal":
            return "High"
        elif __irr == "Medium" and __hum == "Humid":
            return "Medium"
        elif __irr == "Low" or __temp == "Hot":
            return "Low"
        elif __irr == "High" and __wind == "Breezy":
            return "High"
        else:
            return "Medium"
        
    @staticmethod
    def defuzzify(fuzzy_output, duration, area, efficiency):
        __base_power = 1000 * area * efficiency

        if fuzzy_output == "High":
            factor = 0.9
        elif fuzzy_output == "Medium":
            factor = 0.5
        else:
            factor = 0.2

        __energy = __base_power * factor * duration
        return __energy

class SolarPanel:
    def __init__(self, area = 1.6, effciency = 0.18):
        self.__area = area
        self.__efficeiency = effciency

    def _calculatePower(self, irradiance: int, temperature: int, humidity: int, wind_speed: int, duration_hours: int = 1):
        __linguistics_values = Fuzzifier.fuzzify(irradiance, temperature, humidity, wind_speed)
        __fuzzy_output = Fuzzifier.inference(__linguistics_values)
        __energy = Fuzzifier.defuzzify(__fuzzy_output, duration_hours, self.__area, self.__efficeiency)

        return {
            'linguistic_values': __linguistics_values,
            'fuzzy_output': __fuzzy_output,
            'energy': __energy
        }

weather_presets = {
    "sunny_day": {
        "name": "Sunny Day",
        "description": "Clear skies with moderate temperature and light breeze",
        "irradiance": 800,      # High
        "temperature": 25,      # Moderate
        "humidity": 45,         # Normal
        "wind_speed": 4,        # Breezy
        "expected_output": "High"
    },
    "cloudy_day": {
        "name": "Cloudy Day",
        "description": "Overcast with reduced sunlight and comfortable conditions",
        "irradiance": 400,      # Medium
        "temperature": 22,      # Moderate
        "humidity": 60,         # Normal
        "wind_speed": 3,        # Breezy
        "expected_output": "Medium"
    },
    "rainy_day": {
        "name": "Rainy Day",
        "description": "Heavy cloud cover with high humidity and light rain",
        "irradiance": 150,      # Low
        "temperature": 18,      # Moderate
        "humidity": 85,         # Humid
        "wind_speed": 5,        # Breezy
        "expected_output": "Low"
    },
    "hot_dry_day": {
        "name": "Hot Dry Day",
        "description": "Intense heat with low humidity and calm conditions",
        "irradiance": 900,      # High
        "temperature": 35,      # Hot
        "humidity": 25,         # Dry
        "wind_speed": 1,        # Calm
        "expected_output": "Low"  # Because temperature is Hot
    },
    "humid_day": {
        "name": "Humid Day",
        "description": "Moderate temperature with high humidity and medium sunlight",
        "irradiance": 500,      # Medium
        "temperature": 28,      # Moderate
        "humidity": 75,         # Humid
        "wind_speed": 2,        # Breezy
        "expected_output": "Medium"  # Because irradiance=Medium and humidity=Humid
    },
    "windy_day": {
        "name": "Windy Day",
        "description": "Strong winds with good sunlight and moderate conditions",
        "irradiance": 700,      # High
        "temperature": 20,      # Moderate
        "humidity": 50,         # Normal
        "wind_speed": 8,        # Windy
        "expected_output": "High"  # Because irradiance=High and wind=Breezy (but actually Windy)
    },
    "cold_day": {
        "name": "Cold Day",
        "description": "Chilly weather with limited sunlight",
        "irradiance": 300,      # Medium
        "temperature": 10,      # Cold
        "humidity": 40,         # Normal
        "wind_speed": 4,        # Breezy
        "expected_output": "Medium"
    },
    "perfect_solar_day": {
        "name": "Perfect Solar Day",
        "description": "Ideal conditions for maximum solar energy production",
        "irradiance": 850,      # High
        "temperature": 27,      # Moderate
        "humidity": 55,         # Normal
        "wind_speed": 3,        # Breezy
        "expected_output": "High"  # Matches the first rule exactly
    }
}

def get_preset_energy(preset_key, duration_hours=1):
    panel = SolarPanel()
    preset = weather_presets[preset_key]
    
    result = panel._calculatePower(
        irradiance=preset["irradiance"],
        temperature=preset["temperature"],
        humidity=preset["humidity"],
        wind_speed=preset["wind_speed"],
        duration_hours=duration_hours
    )
    
    return result

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class AnimatedGIF:
    def __init__(self, label, gif_path):
        self.label = label
        self.gif_path = gif_path
        self.frames = []
        self.current_frame = 0
        self.animation_id = None
        self.load_gif()
        
    def load_gif(self):
        try:
            if os.path.exists(self.gif_path):
                gif = Image.open(self.gif_path)
                
                self.frames = []
                try:
                    while True:
                        frame = gif.copy()
                        frame = frame.resize((640, 480), Image.Resampling.LANCZOS)
                        ctk_image = ctk.CTkImage(light_image=frame, dark_image=frame, size=(640, 480))
                        self.frames.append(ctk_image)
                        
                        gif.seek(gif.tell() + 1)
                        
                except EOFError:
                    pass
                
            else:
                print(f"GIF file not found: {self.gif_path}")
                self.frames = []
                
        except Exception as e:
            print(f"Error loading GIF {self.gif_path}: {e}")
            self.frames = []
    
    def animate(self):
        if self.frames:
            self.label.configure(image=self.frames[self.current_frame], text="")
            
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            
            self.animation_id = self.label.after(100, self.animate)
        
    def stop_animation(self):
        if self.animation_id:
            self.label.after_cancel(self.animation_id)
            self.animation_id = None

class SolarPanelApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Solar Panel Energy Calculator")
        self.geometry("1200x800")
        
        self.weather_gifs = {
            "sunny_day": "gifs/sunny.gif",
            "cloudy_day": "gifs/cloudy.gif",
            "rainy_day": "gifs/rainy.gif",
            "hot_dry_day": "gifs/hot.gif",
            "humid_day": "gifs/humid.gif",
            "windy_day": "gifs/windy.gif",
            "cold_day": "gifs/cold.gif",
            "perfect_solar_day": "gifs/perfect.gif"
        }
        
        self.current_gif = None
        self.setup_ui()
        
    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.left_frame = ctk.CTkFrame(self.main_frame, width=350)
        self.left_frame.pack(side="left", fill="y", padx=(0, 10))
        self.left_frame.pack_propagate(False)
        
        self.right_frame = ctk.CTkFrame(self.main_frame)
        self.right_frame.pack(side="right", fill="both", expand=True)
        
        self.setup_left_panel()
        self.setup_right_panel()
        
    def setup_left_panel(self):
        self.canvas = tk.Canvas(self.left_frame, highlightthickness=0, bg="#2b2b2b" if ctk.get_appearance_mode() == "Dark" else "#dbdbdb")
        self.scrollbar = ctk.CTkScrollbar(self.left_frame, orientation="vertical", command=self.canvas.yview)
        self.scrollable_frame = ctk.CTkFrame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        self.scrollable_frame.bind("<Enter>", self._bind_mousewheel)
        self.scrollable_frame.bind("<Leave>", self._unbind_mousewheel)
        
        title_label = ctk.CTkLabel(self.scrollable_frame, text="Weather Presets", 
                                  font=ctk.CTkFont(size=20, weight="bold"))
        title_label.pack(pady=20)
        
        duration_frame = ctk.CTkFrame(self.scrollable_frame)
        duration_frame.pack(pady=10, padx=20, fill="x")
        
        ctk.CTkLabel(duration_frame, text="Duration (hours):").pack()
        self.duration_var = ctk.StringVar(value="1")
        duration_entry = ctk.CTkEntry(duration_frame, textvariable=self.duration_var)
        duration_entry.pack(pady=5)
        
        presets_label = ctk.CTkLabel(self.scrollable_frame, text="Select Weather Preset:", 
                                    font=ctk.CTkFont(weight="bold"))
        presets_label.pack(pady=(20, 10), padx=20, anchor="w")
        
        self.preset_buttons = {}
        for preset_key, preset_data in weather_presets.items():
            btn_frame = ctk.CTkFrame(self.scrollable_frame)
            btn_frame.pack(pady=2, padx=20, fill="x")
            
            btn = ctk.CTkButton(
                btn_frame,
                text=preset_data["name"],
                command=lambda key=preset_key: self.select_preset(key),
                height=40,
                corner_radius=10,
                anchor="w"
            )
            btn.pack(fill="x")
            self.preset_buttons[preset_key] = btn
            
            desc_label = ctk.CTkLabel(btn_frame, 
                                     text=preset_data["description"], 
                                     font=ctk.CTkFont(size=10),
                                     text_color="gray",
                                     wraplength=280)
            desc_label.pack(fill="x", pady=(0, 5))
        
        custom_label = ctk.CTkLabel(self.scrollable_frame, text="Custom Input", 
                                   font=ctk.CTkFont(weight="bold"))
        custom_label.pack(pady=(30, 10), padx=20, anchor="w")
        
        custom_frame = ctk.CTkFrame(self.scrollable_frame)
        custom_frame.pack(pady=5, padx=20, fill="x")
        
        inputs = [
            ("Irradiance (W/m²)", "irradiance", 0, 1000),
            ("Temperature (°C)", "temperature", -10, 50),
            ("Humidity (%)", "humidity", 0, 100),
            ("Wind Speed (m/s)", "wind_speed", 0, 20)
        ]
        
        self.input_vars = {}
        for label, key, min_val, max_val in inputs:
            input_frame = ctk.CTkFrame(custom_frame)
            input_frame.pack(fill="x", pady=3)
            
            ctk.CTkLabel(input_frame, text=label, width=120).pack(side="left", padx=(0, 10))
            var = ctk.StringVar(value="0")
            entry = ctk.CTkEntry(input_frame, textvariable=var, width=100)
            entry.pack(side="right")
            self.input_vars[key] = var
        
        custom_btn_frame = ctk.CTkFrame(self.scrollable_frame)
        custom_btn_frame.pack(pady=15, padx=20, fill="x")
        
        custom_btn = ctk.CTkButton(
            custom_btn_frame,
            text="Calculate Custom Weather",
            command=self.calculate_custom,
            height=35,
            fg_color="#2E86AB",
            hover_color="#1F6AA5"
        )
        custom_btn.pack(fill="x")
        
        ctk.CTkLabel(self.scrollable_frame, text="").pack(pady=10)
        
    def _bind_mousewheel(self, event):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
    def _unbind_mousewheel(self, event):
        self.canvas.unbind_all("<MouseWheel>")
        
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
    def setup_right_panel(self):
        self.vis_frame = ctk.CTkFrame(self.right_frame, height=300)
        self.vis_frame.pack(fill="x", pady=(0, 10))
        self.vis_frame.pack_propagate(False)
        
        self.gif_label = ctk.CTkLabel(
            self.vis_frame, 
            text="Select a weather preset to visualize", 
            font=ctk.CTkFont(size=16, weight="bold"),
            height=280,
            width=250
        )
        self.gif_label.pack(expand=True, fill="both", padx=20, pady=20)
        
        results_frame = ctk.CTkFrame(self.right_frame)
        results_frame.pack(fill="both", expand=True)
        
        self.tabview = ctk.CTkTabview(results_frame)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.tabview.add("Linguistic Values")
        self.tabview.add("Energy Output")
        self.tabview.add("Details")
        
        linguistic_frame = ctk.CTkFrame(self.tabview.tab("Linguistic Values"))
        linguistic_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(linguistic_frame, text="Fuzzy Linguistic Values:", 
                    font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 10))
        
        self.linguistic_text = ctk.CTkTextbox(linguistic_frame, height=100)
        self.linguistic_text.pack(fill="both", expand=True)
        self.linguistic_text.configure(state="disabled")
        
        energy_frame = ctk.CTkFrame(self.tabview.tab("Energy Output"))
        energy_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.energy_label = ctk.CTkLabel(energy_frame, text="Energy: 0.00 Wh", 
                                        font=ctk.CTkFont(size=24, weight="bold"))
        self.energy_label.pack(pady=20)
        
        self.fuzzy_output_label = ctk.CTkLabel(energy_frame, text="Fuzzy Output: -", 
                                              font=ctk.CTkFont(size=16))
        self.fuzzy_output_label.pack(pady=10)
        
        efficiency_frame = ctk.CTkFrame(energy_frame)
        efficiency_frame.pack(pady=10)
        
        ctk.CTkLabel(efficiency_frame, text="Panel Specifications:", 
                    font=ctk.CTkFont(weight="bold")).pack()
        ctk.CTkLabel(efficiency_frame, text="Area: 1.6 m² | Efficiency: 18%").pack()
        
        details_frame = ctk.CTkFrame(self.tabview.tab("Details"))
        details_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(details_frame, text="Weather Details:", 
                    font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 10))
        
        self.details_text = ctk.CTkTextbox(details_frame, height=100)
        self.details_text.pack(fill="both", expand=True)
        self.details_text.configure(state="disabled")

    def load_and_display_gif(self, preset_key):
        if self.current_gif:
            self.current_gif.stop_animation()
        
        gif_path = self.weather_gifs.get(preset_key, "")
        
        if gif_path and os.path.exists(gif_path):
            try:
                self.current_gif = AnimatedGIF(self.gif_label, gif_path)
                self.current_gif.animate()
                return True
            except Exception as e:
                print(f"Error displaying GIF: {e}")
                return False
        else:
            print(f"GIF file not found: {gif_path}")
            return False
    
    def display_fallback_visual(self, preset_key, preset_data):
        weather_emojis = {
            "sunny_day": "☀️",
            "cloudy_day": "⛅",
            "rainy_day": "🌧️", 
            "hot_dry_day": "🔥",
            "humid_day": "💧",
            "windy_day": "💨",
            "cold_day": "❄️",
            "perfect_solar_day": "✨"
        }
        
        emoji = weather_emojis.get(preset_key, "🌤️")
        fallback_text = f"{emoji}\n\n{preset_data['name']}\n\n{preset_data['description']}"
        
        if self.current_gif:
            self.current_gif.stop_animation()
        
        self.gif_label.configure(image="", text=fallback_text)
        
    def select_preset(self, preset_key):
        preset = weather_presets[preset_key]
        try:
            duration = float(self.duration_var.get())
            if duration <= 0:
                raise ValueError("Duration must be positive")
        except ValueError:
            self.show_error("Please enter a valid positive number for duration")
            return
        
        result = get_preset_energy(preset_key, duration)
        
        self.update_visualization(preset_key, preset, result)
        
        if not self.load_and_display_gif(preset_key):
            self.display_fallback_visual(preset_key, preset)
        
        for key, btn in self.preset_buttons.items():
            if key == preset_key:
                btn.configure(fg_color="#2E86AB", hover_color="#1F6AA5")
            else:
                btn.configure(fg_color=["#3B8ED0", "#1F6AA5"], hover_color=["#36719F", "#144A75"])
        
    def calculate_custom(self):
        try:
            irradiance = int(self.input_vars["irradiance"].get())
            temperature = int(self.input_vars["temperature"].get())
            humidity = int(self.input_vars["humidity"].get())
            wind_speed = int(self.input_vars["wind_speed"].get())
            duration = float(self.duration_var.get())
            
            if any(val < 0 for val in [irradiance, humidity, wind_speed, duration]):
                raise ValueError("Values cannot be negative")
                
            panel = SolarPanel()
            result = panel._calculatePower(irradiance, temperature, humidity, wind_speed, duration)
            
            closest_preset = self.find_closest_preset(irradiance, temperature, humidity, wind_speed)
            
            self.update_visualization(closest_preset, weather_presets[closest_preset], result, is_custom=True)
            
            if not self.load_and_display_gif(closest_preset):
                self.display_custom_fallback(irradiance, temperature, humidity, wind_speed)
            
        except ValueError as e:
            self.show_error(f"Please enter valid numbers for all fields: {str(e)}")
    
    def display_custom_fallback(self, irradiance, temperature, humidity, wind_speed):
        if self.current_gif:
            self.current_gif.stop_animation()
        
        custom_text = f"🌤️\n\nCustom Weather\n\nIrradiance: {irradiance} W/m²\nTemp: {temperature}°C\nHumidity: {humidity}%\nWind: {wind_speed} m/s"
        self.gif_label.configure(image="", text=custom_text)
        
    def find_closest_preset(self, irradiance, temperature, humidity, wind_speed):
        min_distance = float('inf')
        closest_preset = "sunny_day"
        
        for preset_key, preset in weather_presets.items():
            distance = (
                abs(irradiance - preset["irradiance"]) +
                abs(temperature - preset["temperature"]) +
                abs(humidity - preset["humidity"]) +
                abs(wind_speed - preset["wind_speed"])
            )
            
            if distance < min_distance:
                min_distance = distance
                closest_preset = preset_key
                
        return closest_preset
        
    def update_visualization(self, preset_key, preset_data, result, is_custom=False):
        self.linguistic_text.configure(state="normal")
        self.linguistic_text.delete("1.0", "end")
        linguistic_text = "\n".join([f"• {k}: {v}" for k, v in result['linguistic_values'].items()])
        self.linguistic_text.insert("1.0", linguistic_text)
        self.linguistic_text.configure(state="disabled")
        
        self.energy_label.configure(text=f"Energy Output: {result['energy']:.2f} Wh")
        self.fuzzy_output_label.configure(text=f"Fuzzy Classification: {result['fuzzy_output']}")
        
        self.details_text.configure(state="normal")
        self.details_text.delete("1.0", "end")
        
        if is_custom:
            details = f"""Custom Weather (closest to {preset_data['name']})

Input Values:
• Irradiance: {self.input_vars['irradiance'].get()} W/m²
• Temperature: {self.input_vars['temperature'].get()}°C
• Humidity: {self.input_vars['humidity'].get()}%
• Wind Speed: {self.input_vars['wind_speed'].get()} m/s
• Duration: {self.duration_var.get()} hours

Fuzzy Output: {result['fuzzy_output']}
"""
        else:
            details = f"""Preset: {preset_data['name']}
Description: {preset_data['description']}

Input Values:
• Irradiance: {preset_data['irradiance']} W/m²
• Temperature: {preset_data['temperature']}°C
• Humidity: {preset_data['humidity']}%
• Wind Speed: {preset_data['wind_speed']} m/s
• Duration: {self.duration_var.get()} hours

Expected Output: {preset_data['expected_output']}
Actual Output: {result['fuzzy_output']}
"""
        
        self.details_text.insert("1.0", details)
        self.details_text.configure(state="disabled")
        
    def show_error(self, message):
        error_window = ctk.CTkToplevel(self)
        error_window.title("Error")
        error_window.geometry("400x150")
        error_window.transient(self)
        error_window.grab_set()
        
        ctk.CTkLabel(error_window, text=message, wraplength=350).pack(pady=20, padx=20)
        ctk.CTkButton(error_window, text="OK", command=error_window.destroy).pack(pady=10)

    def on_closing(self):
        """Clean up when closing the app"""
        if self.current_gif:
            self.current_gif.stop_animation()
        self.destroy()

if __name__ == '__main__':
    app = SolarPanelApp()
    
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    app.mainloop()