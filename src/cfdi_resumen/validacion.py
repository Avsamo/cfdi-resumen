import re

def rfc_valido(rfc):
    rfc = rfc.upper()
    patron_rfc = r"^[A-Z&Ñ]{4}[0-9]{2}(?:0[1-9]|1[0-2])[0-9]{2}[A-Z0-9]{3}$"

    if re.fullmatch(patron_rfc, rfc):
        return True    
    else:
        return False
