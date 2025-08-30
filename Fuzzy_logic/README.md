# SOLAR PANEL - Fuzzy Logic

This project demonstrates a **solar panel fuzzy logic system** using Python and `customtkinter`.

## Created by
- John Francis Bautista
- Jessa Mae Jamila

---
## Requirements
- Pillow
- Customtkinter

---

## Linguistic Fuzzy Logic 

### Inputs (Linguistic Variables) 
- **Irradiance (W/m²)** → *Low, Medium, High*  
- **Temperature (°C)** → *Cold, Moderate, Hot*  
- **Humidity (%)** → *Dry, Normal, Humid*  
- **Wind Speed (m/s)** → *Calm, Breezy, Windy*

### Outputs  
1. **Energy Output (Wh):** Estimated based on panel area, efficiency, duration, and fuzzy classification.
2. **Fuzzy Output:** Low, Medium, or High solar production.
3. **Linguistic Report:** Natural-language summary of weather conditions.