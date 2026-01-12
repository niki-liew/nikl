import lexer
import commands
import manip

debugMode = True

code = lexer.lex(open('test.nikl', 'rt'))

line = 1
onWord = 0
stack = []
variables = []

while onWord < len(code):
    i = code[onWord]

    if i == ';':
        stack = manip.inListRemoveUntil(';', stack)
        stack = manip.inListRemoveUntil('\n', stack)

        if stack[0] == 'let': variables.append(commands.let(line, stack, variables))
        elif manip.getThingInStringInList2DLiteral(str(stack[0]), variables, 0) == 1: variables = commands.variableChangeValue(line, stack, variables)
        else: stack.append(commands.math(line, stack, variables)); stack.pop(len(stack) - 2); stack.pop(len(stack) - 3); stack.pop(len(stack) - 4)

        stack = []

    stack.append(i)

    onWord += 1