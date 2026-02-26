import math

def heat_index_celsius(T, RH):
    Tf = (T * 9/5) + 32

    HI = (-42.379 + 
          2.04901523 * Tf + 
          10.14333127 * RH - 
          0.22475541 * Tf * RH - 
          0.00683783 * Tf * Tf - 
          0.05481717 * RH * RH + 
          0.00122874 * Tf * Tf * RH + 
          0.00085282 * Tf * RH * RH - 
          0.00000199 * Tf * Tf * RH * RH)

    return (HI - 32) * 5/9


def wet_bulb_temperature(T, RH):
    return T * math.atan(0.151977 * (RH + 8.313659)**0.5) + \
           math.atan(T + RH) - \
           math.atan(RH - 1.676331) + \
           0.00391838 * RH**1.5 * math.atan(0.023101 * RH) - \
           4.686035


def wbgt(T, RH):
    Tw = wet_bulb_temperature(T, RH)
    return 0.7 * Tw + 0.3 * Timport math

def heat_index_celsius(T, RH):
    Tf = (T * 9/5) + 32

    HI = (-42.379 + 
          2.04901523 * Tf + 
          10.14333127 * RH - 
          0.22475541 * Tf * RH - 
          0.00683783 * Tf * Tf - 
          0.05481717 * RH * RH + 
          0.00122874 * Tf * Tf * RH + 
          0.00085282 * Tf * RH * RH - 
          0.00000199 * Tf * Tf * RH * RH)

    return (HI - 32) * 5/9


def wet_bulb_temperature(T, RH):
    return T * math.atan(0.151977 * (RH + 8.313659)**0.5) + \
           math.atan(T + RH) - \
           math.atan(RH - 1.676331) + \
           0.00391838 * RH**1.5 * math.atan(0.023101 * RH) - \
           4.686035


def wbgt(T, RH):
    Tw = wet_bulb_temperature(T, RH)
    return 0.7 * Tw + 0.3 * T