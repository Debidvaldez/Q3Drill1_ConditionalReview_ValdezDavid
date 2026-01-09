from pyscript import document, display


def adding_numbers(e): #e for event handling
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    result = num1 + num2
    result2 = result / 2
    display(result2, target="output1")

    if result2 == 100:
        display("WOW!! Perfect!", target="output2")
    elif result2 >= 75:
        display("Passed", target="output2")
    else:
        display("Failed", target="output2")