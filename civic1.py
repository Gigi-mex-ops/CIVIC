preguntas = [   
             
{
                 
    "pregunta":"Who has the power to ratify treaties?",
   "opciones": {
      "A": "The President",
      "B": "The House of Representatives",
      "C": "The Senate",
      "D":"The Supreme Court"
   },

 "respuesta":"C",
 "puntaje": 1,
 "feedback": "The senate"
},
{
     "pregunta":"What is the “Supremacy Clause” in the Constitution?",
    "opciones":{
      "A": "It allows states to ignore federal laws",
      "B": "It establishes that the Constitution and federal laws are the supreme law of the land",
      "C": "It gives the President supreme authority",
      "D": "It guarantees individual freedoms"
  },

 "respuesta":"B",
 "puntaje": 1,
 "feedback": "It establishes that the Constitution and federal laws are the supreme law of the land"

},
{
    
  "pregunta":"Which amendment guarantees the right to a speedy and public trial?",
 "opciones":{
     "A": "First Amendment",
     "B": "Fifth Amendment",
     "C": "Sixth Amendment", 
     "D": "Eighth Amendment"
 },
 "respuesta":"C",
 "puntaje": 1,
 "feedback": "Sixth Amendment"
},
{
  "pregunta":"What is the difference between civil liberties and civil rights?",
 "opciones":{
     "A":"Civil liberties are protections from the government; civil rights protect against discrimination",
     "B": "Civil liberties protect property; civil rights protect speech",
     "C": "Civil liberties apply to adults; civil rights apply to children",
     "D": "There is no difference"
},
 "respuesta":"A",
 "puntaje": 1,
 "feedback": "Civil liberties are protections from the government; civil rights protect against discrimination"
},
{
  "pregunta":"Who is next in line if the President cannot serve?",
 "opciones":{
     "A": "Secretary of State",
     "B": "Vice President",
     "C": "Speaker of the House",
     "D": "Chief Justice"

},
 "respuesta":"B",
 "puntaje": 1,
 "feedback": "Vice president"
},
{
 "pregunta":"What is the main function of the Executive Branch?",
     "opciones":{
     "A": "Make laws",
     "B": "Interpret laws",
     "C": "Enforce and carry out laws",
     "D": "Control the courts"
},
 "respuesta":"C",
 "puntaje": 1,
 "feedback": "Enforce and carry out laws "
},
{
  "pregunta":"Which constitutional amendment gave women the right to vote?",
 "opciones": {
     "A":"15th Amendment",
     "B":"19th Amendment",
     "C":"21st Amendment",
     "D":"26th Amendment"
},
 "respuesta":"B",
 "puntaje": 1,
 "feedback": "19th Amendment"
},
{
  "pregunta":"What is judicial review?",
 "opciones": {
     "A":"The ability of Congress to review court decisions",
     "B":"The power of courts to declare laws or executive actions unconstitutional",
     "C":"The process of electing judges",
     "D":"The review of presidential appointments"
},
    "respuesta":"B",
    "puntaje": 1,
     "feedback": "The power of courts to declare laws or executive actions unconstitutional"
},
{
     "pregunta":"What is the process for proposing an amendment to the Constitution?",
 "opciones": {
     "A":"Simple majority in Congress",
     "B":"Two-thirds of both houses of Congress or two-thirds of state legislatures",
     "C":"Presidential approval only",
     "D":"Supreme Court recommendation"
},
 "respuesta":"B",
  "puntaje": 1,
  "feedback": "Two-thirds of both houses of Congress or two-thirds of state legislatures"
},
{
  "pregunta":"What is the necessary and proper clause?",
 "opciones":{
     "A":"It allows states to pass any law",
     "B":"It allows Congress to make laws needed to carry out its powers",
     "C":"It requires the President to approve all laws",
     "D":"It prevents the federal government from passing laws"
},
  "respuesta":"B",
 "puntaje": 1,
 "feedback":"It allows Congress to make laws needed to carry out its powers"

},         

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