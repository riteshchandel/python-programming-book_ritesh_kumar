import copy

marks = [["Asha", [88, 92]], ["Ravi", [74, 69]]]
alias = marks                          # same list
shallow = list(marks)                  # new outer, shared inner lists
deep = copy.deepcopy(marks)            # everything copied

marks[0][1].append(95)                 # change an innermost list
marks.append(["Meera", [91]])          # change the outer list

print("alias  :", len(alias), alias[0])
print("shallow:", len(shallow), shallow[0])
print("deep   :", len(deep), deep[0])
print(alias is marks, shallow[0] is marks[0], deep[0] is marks[0])
