from pyscript import document

def get(x):
    v = document.getElementById(x).value
    if v == "":
        v = "0"
    return float(v)

def button(e):
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value
    document.getElementById("studentname").innerHTML = fname + " " + lname

    Science = get("Science")
    Math = get("Math")
    English = get("English")
    SS = get("SS")
    ICT = get("ICT")
    PE = get("PE")

    avg = (Science + Math + English + SS + ICT + PE) / 6
    avg = round(avg, 2)

    t = (
        "Science: " + str(Science) + "<br>"
        "Math: " + str(Math) + "<br>"
        "English: " + str(English) + "<br>"
        "SS: " + str(SS) + "<br>"
        "ICT: " + str(ICT) + "<br>"
        "PE: " + str(PE)
    )

    document.getElementById("output").innerHTML = t
    document.getElementById("output2").innerHTML = "Your general weighted average is " + str(avg)
