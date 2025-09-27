# Define parent relationships
parent_relationships = [
    ('Hasib', 'Rakib'),
    ('Rakib', 'Sohel'),
    ('Rakib', 'Rebeka'),
    ('Rashid', 'Hasib')
]

# Define gender information
male_individuals = {'Hasib', 'Rakib', 'Sohel', 'Rashid'}
female_individuals = {'Rebeka'}

# Rules for determining siblings
def sibling(X, Y):
    for Z in male_individuals | female_individuals:
        if (Z, X) in parent_relationships and (Z, Y) in parent_relationships and X != Y:
            return True
    return False

# Rules for determining brothers
def brother(X, Y):
    return sibling(X, Y) and X in male_individuals

# Rules for determining sisters
def sister(X, Y):
    return sibling(X, Y) and X in female_individuals

# Rules for determining uncles
def uncle(X, Y):
    for Z in male_individuals:
        if brother(X, Z) and (Z, Y) in parent_relationships:
            return True
    return False

# Rules for determining aunts
def aunt(X, Y):
    for Z in female_individuals:
        if sister(X, Z) and (Z, Y) in parent_relationships:
            return True
    return False

# Input section
X = input("Enter the first individual: ")
Y = input("Enter the second individual: ")

# Output
print("Siblings:", sibling(X, Y))
print("Brothers:", brother(X, Y))
print("Sisters:", sister(X, Y))
print("Uncles:", uncle(X, Y))
print("Aunts:", aunt(X, Y))
