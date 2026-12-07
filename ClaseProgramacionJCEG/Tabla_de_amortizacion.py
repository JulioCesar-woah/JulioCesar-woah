while True:
    try:
        monto = float(input("Ingresa el monto del préstamo: "))
        if monto > 0:
            break
        else:
            print("Error. El monto debe ser mayor a 0.")
    except ValueError:
        print("Error. Ingrese solo numeros")
    
while True:
    try:
        tasa_interes_mensual = float(input("Ingrese porcentaje del interes mensual: "))
        if tasa_interes_mensual > 0:
            break
        else:
                print("Error. Sea serio.")
    except ValueError:
        print("Error. Ingrese solo numeros")
    
while True:
    try:
        plazo_meses = int(input("Ingresa el plazo en meses: "))
        if plazo_meses > 0:
            break
        else:
            print("Error. Sea serio")
    except ValueError:
        print("Error. Ingrese solo numeros")        

tasa = tasa_interes_mensual/100
cuota_mensual = monto*(tasa /(1-(1+tasa)**-plazo_meses))
saldo = monto

print(f"{'Mes':<5} | {'Cuota':>12} | {'Interés':>12} | {'Abono Capital':>14} | {'Saldo Restante':>14}")
print("-" * 69)

for mes in range(1, plazo_meses+1):
    interes = saldo*tasa
    abono_capital = cuota_mensual-interes
    saldo -= abono_capital

    saldo_mostrar = 0.0 if abs(saldo) < 1e-9 else saldo

    print(f"{mes:<5} | {cuota_mensual:>12.2f} | {interes:>12.2f} | {abono_capital:>14.2f} | {saldo_mostrar:>14.2f}")