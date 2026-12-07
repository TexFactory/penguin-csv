class Penguin:
    def __init__(self,species,flipper_lenght,culmen_lenght,culmen_depth,body_mass,island,sex):
        self.__species=species
        self.__flipper_lenght=flipper_lenght
        self.__culmen_lenght=culmen_lenght
        self.__culmen_depth=culmen_depth
        self.__body_mass=body_mass
        self.__island=island
        self.__sex=sex

    def get_species(self):
        return self.__species

    def get_flipper_lenght(self):
        return self.__flipper_lenght

    def get_culmen_lenght(self):
        return self.__culmen_lenght

    def get_culmen_depth(self):
        return self.__culmen_depth

    def get_body_mass(self):
        return self.__body_mass

    def get_island(self):
        return self.__island

    def get_sex(self):
        return self.__sex