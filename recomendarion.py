from experta import *

# Definimos un hecho (dato que el sistema conoce)
class Hora(Fact):
    """Representa la hora del día"""
    pass

# Creamos el sistema experto
class RecomendadorBebida(KnowledgeEngine):

    @Rule(Hora(valor=P(lambda x: 5 <= x < 12)))
    def recomendar_cafe(self):
        print("Recomendación: Tomá un agua, es de mañana ")

    @Rule(Hora(valor=P(lambda x: 12 <= x < 18)))
    def recomendar_jugo(self):
        print("Recomendación: Tomá un jugo, es mediodía 🧃")

    @Rule(Hora(valor=P(lambda x: 18 <= x <= 23)))
    def recomendar_te(self):
        print("Recomendación: Tomá un té, es de tarde/noche 🍵")

    @Rule(Hora(valor=P(lambda x: x < 5)))
    def recomendar_agua(self):
        print("Recomendación: Tomá agua, es de madrugada 💧")

# Ejecutamos el sistema
if __name__ == "__main__":
    motor = RecomendadorBebida()
    motor.reset()

    hora_actual = int(input("¿Qué hora es (0-23)? "))
    motor.declare(Hora(valor=hora_actual))

    motor.run()