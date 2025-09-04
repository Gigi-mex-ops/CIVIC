# Un diccionario para guardar las preguntas y respuestas
preguntas_quiz = {
"What is the main purpose of the Constitution?":"To establish the framework of government and protect citizens rights",

"What principle divides power between national and state governments?":"Federalism",

"What is the system called that allows each branch of government to limit the powers of the others? ":"Checks and balances",

"Who has the power to declare war?":"Congress",

"How many justices are on the U.S. Supreme Court?":"9 justices",

"Which amendment protects freedom of speech, religion, and the press?":"The First Amendment",

"What is the term for the division of government into three branches?":"Separation of powers",

"What is the main responsibility of the legislative branch?":"To make laws",

"Which branch of government interprets laws?":"The judicial branch",

"What is required to override a presidential veto?":"A two-thirds vote in both the House and Senate"
}

# Variable para contar los puntos
puntaje = 0

# Bucle para recorrer cada pregunta en el diccionario
for pregunta, respuesta_correcta in preguntas_quiz.items():
    print(pregunta)  # Muestra la pregunta
    respuesta_usuario = input("Tu respuesta: ")  # Pide la respuesta al usuario

    # Comprueba si la respuesta del usuario es correcta (sin importar mayúsculas)
    if respuesta_usuario.lower() == respuesta_correcta.lower():
        print("¡Correcto! 🎉")
        puntaje += 1  # Suma 1 al puntaje
    else:
        print(f"Incorrecto. La respuesta correcta era: {respuesta_correcta} 😕")

# Muestra el resultado final
print(f"\n¡Quiz terminado! Tu puntaje final es: {puntaje} de {len(preguntas_quiz)}")