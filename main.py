import os
from domain.validator import PenguinValidator
from repository.penguin_reposity import PengiunRepo
from controller.penguin_controller import PenguinController
from ui.console import Console

def main():
    data_dir="data"
    repo=PengiunRepo(data_dir)
    validator=PenguinValidator()

    if os.path.isfile(os.path.join(data_dir, "penguins.csv")) and not os.path.isfile(
            os.path.join(data_dir, "penguins_data.csv")
    ):
        print(repo.create_clean_penguins_data())

    controller = PenguinController(repo, validator)
    ui = Console(controller)
    ui.run()

if __name__=="__main__":
    main()