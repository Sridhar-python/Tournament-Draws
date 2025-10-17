import random
from collections import defaultdict

def create_tournament_draw_with_8_fields(total_students, students_coaches):
    # Ensure each pool has 8 fields
    fields_per_pool = 8
    num_pools = (total_students + fields_per_pool - 1) // fields_per_pool  # Calculate number of pools
    closest_progression = num_pools * fields_per_pool  # Closest multiple of 8

    # Calculate byes
    byes = closest_progression - total_students

    # Shuffle the students and assign byes randomly
    students = list(students_coaches.keys())
    random.shuffle(students)
    byes_students = random.sample(students, byes) if byes > 0 else []

    # Remove students with byes from the main student list
    students = [student for student in students if student not in byes_students]

    # Assign students to pools
    pools = defaultdict(list)
    pool_num = 1

    # Assign students to pools in a round-robin manner until they are distributed
    for student in students:
        pools[pool_num].append(student)
        pool_num = (pool_num % num_pools) + 1

    # Shuffle byes and distribute them randomly across the pools to fill 8 fields per pool
    for bye_student in byes_students:
        # Find a pool with fewer than 8 students
        available_pools = [p for p in pools if len(pools[p]) < fields_per_pool]
        if available_pools:
            selected_pool = random.choice(available_pools)
            pools[selected_pool].append(bye_student)

    # Ensure that each pool has exactly 8 fields by adding byes if necessary
    for pool_num in range(1, num_pools + 1):
        while len(pools[pool_num]) < fields_per_pool:
            pools[pool_num].append('BYE')

    # Print the pool assignments
    result = {
        'Pools': pools,
        'Byes': byes_students  # List of students assigned as byes
    }

    return result

# Input the number of coaches and students
total_students = int(input("Enter the total number of students: "))
total_coaches = int(input("Enter the total number of coaches: "))

# Automatically assign students to coaches
students_coaches = {}
for i in range(1, total_students + 1):
    coach_number = (i % total_coaches) + 1
    students_coaches[f"Student{i}"] = f"Coach{coach_number}"

# Run the function
draw_with_8_fields = create_tournament_draw_with_8_fields(total_students, students_coaches)
print(draw_with_8_fields)