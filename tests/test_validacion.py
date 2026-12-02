from cfdi_resumen.validacion import rfc_valido

rfc_pruebas = ["MOAS031222RY9", "MOS031222RY9", "MOAS022RY9", "MOAS032222RY9"]
for prueba in rfc_pruebas:
    rfc_valido(prueba)
