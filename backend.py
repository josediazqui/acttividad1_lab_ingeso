def nivel_de_agua(caudal,altura,tiempo,volumen_inicial, radio_tanque):
    volumen = volumen_inicial + caudal * tiempo
    area_tanque = 2 * 3.1416 * radio_tanque*(radio_tanque + altura)
    nivel_del_agua_tanque = volumen / area_tanque

    return nivel_del_agua_tanque