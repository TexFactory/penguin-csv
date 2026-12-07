from domain.exceptions import PenguinAppError
from controller.penguin_controller import PenguinController
class Console:
    def __init__(self,controller):
        self.__controller=controller

    def run(self):
        print("Penguin Data Explorer. Type 'help' for available commands.")
        while True:
            raw_command=input("Enter command: ").strip()

            parts = raw_command.split()
            command = parts[0].lower()
            try:
                if command == "quit" and len(parts) == 1:
                    break
                elif command == "help" and len(parts) == 1:
                    self.__handle_help()
                elif raw_command == "print available_data":
                    self.__handle_print_available_data()
                elif command == "load" and len(parts) == 2:
                    self.__handle_load(parts[1])
                else:
                    print("Invalid command or wrong number of arguments. Type 'help' for usage.")
            except PenguinAppError as err:
                print(err)

    def __handle_help(self):
        print(
                "Available commands:\n"
                "  print available_data         - Lists all .csv files in the data directory\n"
                "  load <filename>              - Loads data from the specified CSV file\n"
                "  filter <attribute> <value>   - Filters penguins (> for numeric, == for string)\n"
                "  describe <attribute>         - Computes min, max, and mean for a numeric attribute\n"
                "  unique <attribute>           - Lists unique values and counts for an attribute\n"
                "  help                         - Displays this help message\n"
                "  quit                         - Exits the program"
        )

    def __handle_print_available_data(self):
        pass

    def __handle_load(self,file):
        self.__controller.load_from_file(file)