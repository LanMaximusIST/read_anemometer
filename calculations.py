import math


def heat_index_celsius(temperature, humidity):
    """
    Heat Index in Celsius

    Use only when:
    - Temperature >= 27 C
    - Relative Humidity >= 40 %
    """
    T = temperature
    RH = humidity

    if T < 27 or RH < 40:
        return None

    HI = (
        -8.784695
        + 1.61139411 * T
        + 2.338549 * RH
        - 0.14611605 * T * RH
        - 0.012308094 * (T ** 2)
        - 0.016424828 * (RH ** 2)
        + 0.002211732 * (T ** 2) * RH
        + 0.00072546 * T * (RH ** 2)
        - 0.000003582 * (T ** 2) * (RH ** 2)
    )
    return round(HI, 1)


def wind_chill_celsius(temperature, wind_speed_kmh):
    """
    Wind Chill in Celsius

    Use only when:
    - Temperature <= 10 C
    - Wind speed >= 4.8 km/h
    """
    T = temperature
    V = wind_speed_kmh

    if T > 10 or V < 4.8:
        return None

    WC = 13.12 + 0.6215 * T - 11.37 * (V ** 0.16) + 0.3965 * T * (V ** 0.16)
    return round(WC, 1)


def wet_bulb_temperature_stull(temperature, humidity):
    """
    Approximate wet-bulb temperature using Stull formula.
    This is an estimate, not a direct sensor measurement.
    """
    T = temperature
    RH = humidity

    tw = (
        T * math.atan(0.151977 * math.sqrt(RH + 8.313659))
        + math.atan(T + RH)
        - math.atan(RH - 1.676331)
        + 0.00391838 * (RH ** 1.5) * math.atan(0.023101 * RH)
        - 4.686035
    )
    return round(tw, 1)


def wbgt_indoor_estimated(temperature, humidity):
    """
    Estimated indoor WBGT.

    True WBGT needs natural wet bulb temperature and globe temperature.
    Since those are not available here, this is an approximation.
    """
    ta = temperature
    tnw = wet_bulb_temperature_stull(temperature, humidity)
    wbgt = 0.7 * tnw + 0.3 * ta
    return round(wbgt, 1)