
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
        
    


if __name__ == '__main__':
    panel = SolarPanel()

    result = panel._calculatePower(
        irradiance=750,
        temperature=28,
        humidity=40,
        wind_speed=3,
        duration_hours=2
    )
    print(result)
