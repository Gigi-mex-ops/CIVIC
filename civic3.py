preguntas = [   
    {
        "pregunta":"What do we call the first ten amendments to the U.S. Constitution?",
        "opciones": {
            "A": "The Bill of Rights",
            "B": "The Federalist Papers",
            "C": "The Articles of Confederation",
            "D": "The Preamble"
        },
        "respuesta":"A",
        "puntaje": 1,
        "feedback": "The first ten amendments are called the Bill of Rights."
    },
    {
        "pregunta":"How many justices are on the U.S. Supreme Court?",
        "opciones":{
            "A": "7",
            "B": "9",
            "C": "11",
            "D": "12"
        },
        "respuesta":"B",
        "puntaje": 1,
        "feedback": "There are 9 Supreme Court justices."
    },
    {
        "pregunta":"Which branch of government makes federal laws?",
        "opciones":{
            "A": "Executive Branch",
            "B": "Legislative Branch",
            "C": "Judicial Branch",
            "D": "State Governments"
        },
        "respuesta":"B",
        "puntaje": 1,
        "feedback": "The Legislative Branch (Congress) makes federal laws."
    },
    {
        "pregunta":"Who signs bills into law?",
        "opciones":{
            "A": "The Supreme Court",
            "B": "The Vice President",
            "C": "The President",
            "D": "The Speaker of the House"
        },
        "respuesta":"C",
        "puntaje": 1,
        "feedback": "The President signs bills into law."
    },
    {
        "pregunta":"What is the capital of the United States?",
        "opciones":{
            "A": "New York City",
            "B": "Washington, D.C.",
            "C": "Philadelphia",
            "D": "Los Angeles"
        },
        "respuesta":"B",
        "puntaje": 1,
        "feedback": "The capital is Washington, D.C."
    }
]

puntaje_total = 0

for q in preguntas:
    print("\n" + q["pregunta"])
    for letra, opcion in q["opciones"].items():
        print(f"{letra}: {opcion}")
    
    respuesta_usuario = input("Tu respuesta (A, B, C, D): ").upper()
    
    if respuesta_usuario == q["respuesta"]:
        print("Correcto! ✅")
        puntaje_total += q["puntaje"]
    else:
        print(f"Incorrecto ❌. {q['feedback']}")

print(f"\nTu puntaje final es: {puntaje_total}/{len(preguntas)}")
