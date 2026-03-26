
# created on 20/03/2026
# last updated on 21/03/2026

# TODO: add comments + explanation

object_types = {"Ma": "Material", 
                "El": "Element", 
                "Is": "Isotopes", 
                "Ge": "Geometry Component", 
                "So": "Particle Source",
                "Ph": "Physics",
                "Vr": "Variance Reduction",
                "Sc": "Scoring",
                "Gr": "Graphics",
                "Tf": "Time Features",
                "Ts": "TOPAS overll control",
                "Va": "Variable"}

data_types    = ["d", "u", "i", "b", "s", "dv", "uv", "iv", "bv", "sv"]
vector_types  = ["dv", "uv", "iv", "bv", "sv"]
unit_types    = ["d", "dv"]
numeric_types = ["d", "u", "i", "b", "dv", "uv", "iv", "bv"]
boolean_types = ["b", "bv"]
string_types = ["s", "sv"]

def is_string(data_type):
    return data_type in string_types

def is_boolean(data_type):
    return data_type in boolean_types

def is_numeric(data_type):
    return data_type in numeric_types

def is_vector(data_type):
    return data_type in vector_types

def is_dimensioned(data_types):
    return data_types in unit_types

def print_types_names():
    print("These are the standard available types in TOPAS:")
    for key, value in object_types.items():
        print(f"{key}: {value}")

def check_type_name(type_name):

    if type_name not in object_types.keys():
        print(f"WARNING: {type_name} is not a standard type in TOPAS.")
        print_types_names()


class TsObject:

    def __init__(self, name, type_name):

        # TODO: ADD EXTRA TEST OF LENGTH OF type_name + WARNING THAT TOPAS ONE A LENGHT OF 2

        check_type_name(type_name)

        self.name = name
        self.type = type_name
        self.parameters = {}

    def validate_data_type(self, data_type, name):

        if data_type not in data_types:
            print(f"WARNING: {data_type} is no valid data type in TOPAS.")
            print(f"Skipping parameter named {name} for object {self.name}")
            return False
        return True

    def add_parameter(self, data_type, value, name=None, unit=None, expression=False):
        
        # TODO: make checks for if parameters is dimensioned or has unit or not....
        if name is None or name == self.name:
            name = self.name

        if self.validate_data_type(data_type, name):
            self.parameters[name] = {"type": data_type, "value": value, "unit": unit, "expression": expression}

    def get_parameter_name(self, name):

        parameter = self.parameters[name]
        
        if name == self.name:
            line = parameter["type"] + ":" + self.type + "/" + self.name
        else:
            line = parameter["type"] + ":" + self.type + "/" + self.name + "/" + name

        return line

    def get_parameter(self, name):

        parameter = self.parameters[name]

        parameter_name = self.get_parameter_name(name)

        parameter_value = ""    

        if not parameter["expression"]: # TODO: optimize expression handling
            if is_vector(parameter["type"]):
                parameter_value += str(len(parameter["value"]))
                if is_boolean(parameter["type"]) or is_string(parameter["type"]):
                    parameter_value += " " + " ".join([f'"{str(value)}"' for value in parameter["value"]])
                else:
                    parameter_value += " " + " ".join([str(value) for value in parameter["value"]])
            else:
                if is_boolean(parameter["type"]) or is_string(parameter["type"]):
                    parameter_value += f'"{str(parameter["value"])}"'
                else:
                    parameter_value += str(parameter["value"])
        else:
            parameter_value += str(parameter["value"])

        if is_dimensioned(parameter["type"]):
            parameter_value += " " + parameter["unit"]

        # TODO: find something clever to get nice "equal sign alignment" -> can also be done at different place in code...

        return parameter_name + " = " + parameter_value

    def get_object(self):

        lines = ""

        for key in self.parameters.keys():
            lines += self.get_parameter(key) + "\n"

        return lines
