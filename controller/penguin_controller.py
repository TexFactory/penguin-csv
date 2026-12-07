from domain.entities import Penguin


class PenguinController:
    NUMERIC_ATTRIBUTES = {
        "flipper_length_mm",
        "culmen_length_mm",
        "culmen_depth_mm",
        "body_mass_g",
    }

    ALL_ATTRIBUTES = {
        "species",
        "flipper_length_mm",
        "culmen_length_mm",
        "culmen_depth_mm",
        "body_mass_g",
        "island",
        "sex",
    }
    def __init__(self,repo,validator):
        self.__repo=repo
        self.__validator=validator

    def get_available_files(self) -> list[str]:
        return self.__file_repo.get_available_files()

    def load_from_file(self,filename):
        penguins=self.__repo.load_from_file(filename)
        for p in penguins:
            self.__validator.validate(p)
        self.__repo.set_all(penguins)
        return self.__repo.size()

    def save_penguins(self, filename, penguins):
        self.__repo.save_to_file(filename, penguins)
