#!/usr/bin/env python3
# Created By: Kaylee R
# Date: 28, 11, 2026
# This program uses a loop
# to find the perfect numbers in a range given by the user


def main():
    # declare variables
    count = 0

    # greet the user
    print("Welcome! Let us find perfect numbers!")

    # get user input of numbers
    user_num1 = input("Enter the first number: ")
    user_num2 = input("Enter the second number: ")

    # check if user input is valid
    try:
        user_int1 = int(user_num1)
        user_int2 = int(user_num2)

        # eliminate negative numbers
        if user_int1 <= 0 or user_int2 <= 0:
            print("Integer inputs must be positive whole numbers")
        else:
            if user_int1 > user_int2:
                temp = user_int1
                user_int1 = user_int2
                user_int2 = temp

            print(
                "The perfect numbers between {} and {} are: ".format(
                    user_int1,
                    user_int2,
                ),
                end="",
            )

            for counter in range(user_int1 + 1, user_int2):
                divisor_sum = 0
                for divider in range(1, counter):
                    if counter % divider == 0:
                        divisor_sum = divisor_sum + divider

                if divisor_sum == counter:
                    if count > 0:
                        print(" , ", end="")
                    print(counter, end="")
                    count = count + 1

            print()

            if count == 0:
                print(
                    "There are no perfect numbers between {} and {}".format(
                        user_int1, user_int2
                    )
                )
    except:
        print("Integer inputs must be whole numbers")


if __name__ == "__main__":
    main()
