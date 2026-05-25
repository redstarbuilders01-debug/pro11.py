def mirror_right_angle(rows):
    for i in range(1, rows + 1):

        # print spaces
        print(" " * (rows - i), end="")

        # print stars
        print("*" * i)

mirror_right_angle(5)