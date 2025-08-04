#1. Definir el valor actual del euro y dolar con respecto al mexicano
#4. realizar la conversion utilizando el tipo de cambio correspondiente
#5. mostrar el reustlado de la conversion al usuario.

#1. Definir el valor actual del euro y dolar con respecto al mexicano


tipo_cambio_eur_a_mxn = 23.70           #Aca tiene que ser de una base de datoss reales
tipo_cambio_usd_a_mxn = 20.75

#2. Solicitar al usuario el tipo de conversion de euro a peso mexicano o dolar a mex.

#while tipo_conversion not in ["EUR", "USD"]:
    #print("Opción no válida. Debe ingresar 'EUR' o 'USD'.")
   # tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ").upper()

tipo_conversion = input("Ingrese la monedad origen para la conversion (EUR/USD)")

#3. Solciitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

if tipo_conversion == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXN es:", resultado)
else:  # ya sabemos que solo puede ser USD
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXN es:", resultado)

#4. Realizar la conversion utilizando el tipo de cambio correspondiente

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a MXN es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El reusltao de la conversion de USD a MXN es: ", resultado)
else:
    print("No esta disponible este tipo de conversion actualmente")


# 1. Definir el valor actual del euro y dólar con respecto al mexicano
#tipo_cambio_eur_a_mxn = 23.70
#tipo_cambio_usd_a_mxn = 20.75

# 2. Solicitar el tipo de conversión y validar la entrada
#tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ").upper()

#while tipo_conversion not in ["EUR", "USD"]:
 #   print("Opción no válida. Debe ingresar 'EUR' o 'USD'.")
  #  tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ").upper()

# 3. Solicitar el monto a convertir
#monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# 4. Realizar la conversión
#if tipo_conversion == "EUR":
 #   resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
  #  print("El resultado de la conversión de EUR a MXN es:", resultado)
#else:  # ya sabemos que solo puede ser USD
 #   resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
  #  print("El resultado de la conversión de USD a MXN es:", resultado)
