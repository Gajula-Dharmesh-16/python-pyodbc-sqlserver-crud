while True:
    print("\nSTUDENT APPLICATION")
    print("1. Insert Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        import insert_student
        input("\nPress Enter to return to main menu...")

    elif choice == "2":
        import view_students
        input("\nPress Enter to return to main menu...")

    elif choice == "3":
        import update_student
        input("\nPress Enter to return to main menu...")

    elif choice == "4":
        import delete_student
        input("\nPress Enter to return to main menu...")

    elif choice == "5":
        print("Exit")
        break

    else:
        print("Invalid choice")
