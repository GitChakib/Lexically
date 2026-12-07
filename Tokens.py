

#NEEDED FOR MATCHING (instead of writing "L/N" just write letters + (same as or) numbers)
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
space = " \t\n\r"
tab = "\n"
epsilon = None       #ε transitions are counted as None since the character ε adds a character when epsilon in reality is empty



class Token:

    def __init__(self, name, string, skip = False):
        self.name = name
        self.string = string
        self.skip = skip


#defining our tokens

#every token is a tuple of a name and a list of characters and whether they can be repeated


IF = Token("IF", [("i", False), ("f", False)]) 
ID = Token("ID", [(letters, False), (letters + numbers, True)])
ELSE = Token("ELSE", [("e", False), ("l", False), ("s", False), ("e", False)])
SKIP = Token("WS", [(space, False), (space, True)], skip=True)
EQUALITY = Token("EQUALITY", [("=", False), ("=", False)])
AFFECT = Token("AFFECT", [("=", False)])
VALUE = Token("VALUE", [(numbers, False), (numbers, True)])
INT = Token("INT", [("i", False), ("n", False), ("t", False)])
ADDITION = Token("ADDITION", [("+", False)])
SUBTRACTION = Token("SUBTRACTION", [("-", False)])
MULTIPLICATION = Token("MULTIPLICATION", [("*", False)])
DO = Token("DO", [("d", False), ("o", False)])
WHILE = Token("WHILE", [("w", False), ("h", False), ("i", False), ("l", False), ("e", False)])
PARENTHESIS_OPEN = Token("PARENTHESIS_OPEN", [("(", False)])
PARENTHESIS_CLOSE = Token("PARENTHESIS_CLOSE", [(")", False)])
LESS_THAN = Token("LESS_THAN", [("<", False)])
MORE_THAN = Token("MORE_THAN", [(">", False)])
FOR = Token("FOR", [("f", False), ("o", False), ("r", False)])
COMMA = Token("COMMA", [(",", False)])
VOID = Token("VOID", [("v", False), ("o", False), ("i", False), ("d", False)])
BRACKET_OPEN = Token("BRACKET_OPEN", [("{", False)])
BRACKET_CLOSE = Token("BRACKET_CLOSE", [("}", False)])
PRINT = Token("PRINT", [("p", False), ("r", False), ("i", False), ("n", False), ("t", False)])
SQ_BRACKET_OPEN = Token("SQ_BRACKET_OPEN", [("[", False)])
SQ_BRACKET_CLOSE = Token("SQ_BRACKET_CLOSE", [("]", False)])
IN = Token("IN", [("i", False), ("n", False)])


TOKENS = [IF, ELSE, PRINT, SKIP, EQUALITY, VOID, IN, AFFECT, SQ_BRACKET_OPEN, SQ_BRACKET_CLOSE, VALUE, INT, ADDITION, SUBTRACTION, MULTIPLICATION, BRACKET_OPEN, BRACKET_CLOSE, DO, WHILE, PARENTHESIS_OPEN, PARENTHESIS_CLOSE, LESS_THAN, MORE_THAN, FOR,
          COMMA, ID
          ]