# created on 20/03/2026
# last updated on 21/03/2026

import os
import PyTopas.objects as obj

# TODO: add comments + explanation

def read_file(file_name):

    with open(file_name, "r") as file:
        lines = file.readlines()
        file.close()

    return lines

def write_file(lines, file_name):

    with open(file_name, "w") as file:
        file.writelines(lines)
        file.close()

class ParameterFile:

    def __init__(self, file_name):

        self.objects = {}
        self.lines = []

        if os.path.isfile(file_name):
            lines = read_file(file_name)
            self.parse_parameter_file(lines)

    def parse_parameter(self, line):

        parameter_name, parameter_value = line.split("=")

        data_type, par_name = parameter_name.split(":")
        parts = par_name.split("/")
        # TODO: look at more flexiblity (what about more then three "/"...)
        obj_type = parts[0]
        obj_name = parts[1].split(" ")[0] # ensures no spaces...
        par_name = parts[-1].split(" ")[0] # ensures no spaces...

        if obj_name not in self.objects.keys():
            self.objects[obj_name] = obj.TsObject(obj_name, obj_type)

        values = [item for item in parameter_value.split(" ") if item != ""]

        try:
            if obj.is_vector(data_type):
                length = int(values[0])
                value = values[1:length+1]
                value = [eval(v) for v in value]
            else:
                value = eval(values[0])
            expression = False
        except:
            value = values[0]
            expression = True

        
        if obj.is_dimensioned(data_type):
            unit = values[-1]
        else:
            unit = None
        
        self.objects[obj_name].add_parameter(data_type, value, par_name, unit, expression)

        return (obj_name, par_name)

    def parse_parameter_file(self, lines):

        for i, line in enumerate(lines):

            if line[0] == "#":
                # comment handling
                self.lines.append(line)
            elif line[0] == " " or line[0] == "\n":
                # skipline handling
                self.lines.append(line)
            elif line.split(" ")[0] == "includeFile":
                # includefile handling
                self.lines.append(line)
            else:
                if line[-1] == "\n":
                    item = self.parse_parameter(line[:-1])
                else:
                    item = self.parse_parameter(line)
                self.lines.append(item)

            # TODO: check for other line types or special cases....

    def convert_to_lines(self):

        lines = []

        for i, line in enumerate(self.lines):

            if isinstance(line, tuple):
                lines.append(self.objects[line[0]].get_parameter(line[1]) + '\n')
            else: 
                lines.append(line)   #-> this can change depending on how we store the other items

        return lines

    def print_parameter_file(self):

        lines = self.convert_to_lines()
        print("".join(lines))

    def write_parameter_file(self, file_name):

        lines = self.convert_to_lines()
        write_file(lines, file_name)
