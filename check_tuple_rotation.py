# Program to check whether two tuples are rotations of each other

tuple1 = tuple(map(int, input("Enter elements of first tuple: ").split()))
tuple2 = tuple(map(int, input("Enter elements of second tuple: ").split()))

is_rotation = False

if len(tuple1) == len(tuple2):

    combined = tuple1 + tuple1
    n = len(tuple1)

    for i in range(n + 1):
        if combined[i:i+n] == tuple2:
            is_rotation = True
            break

if is_rotation:
    print("Tuples are rotations of each other.")
else:
    print("Tuples are not rotations of each other.")