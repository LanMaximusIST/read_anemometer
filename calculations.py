# calculations.py

def heat_index_celsius(temperature, humidity):
    # Simple Heat Index formula in Celsius
    T = temperature
    R = humidity
    HI = (
        -8.784695 + 1.61139411*T + 2.338549*R - 0.14611605*T*R 
        - 0.012308094*T**2 - 0.016424828*R**2 + 0.002211732*T**2*R 
        + 0.00072546*T*R**2 - 0.000003582*T**2*R**2
    )
    return round(HI, 1)

def wbgt(temperature, humidity):
    # Approximate indoor WBGT (simplified)
    T = temperature
    R = humidity
    WBGT = 0.7*T + 0.3*(T*R/100)  # very rough estimate
    return round(WBGT, 1)