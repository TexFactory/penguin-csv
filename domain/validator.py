from domain.entities import Penguin
from domain.exceptions import ValidationError
class PenguinValidator:
    VALID_SPECIES = {"Chinstrap", "Adelie", "Gentoo"}
    VALID_ISLANDS = {"Biscoe", "Dream", "Torgersen"}
    VALID_SEXES = {"MALE", "FEMALE"}
    def validate(self, penguin : Penguin):
        errors=[]
        species = penguin.get_species()
        if not isinstance(species, str) or not species.strip():
            errors.append("Species cannot be empty.")
        elif species not in self.VALID_SPECIES:
            errors.append(f"Invalid species '{species}'. Must be one of {sorted(self.VALID_SPECIES)}.")

        island=penguin.get_island()
        if not isinstance(island,str) or not island.strip():
            errors.append("Island cannot be empty.")
        elif island not in self.VALID_ISLANDS:
            errors.append(f"Invalid island '{island}'. Must be one of {sorted(self.VALID_ISLANDS)}.")

        sex = penguin.get_sex()
        if not isinstance(sex, str) or not sex.strip():
            errors.append("Sex cannot be empty.")
        elif sex not in self.VALID_SEXES:
            errors.append(f"Invalid sex '{sex}'. Must be MALE or FEMALE.")

        numeric_checks = [
            ("flipper_length_mm", penguin.get_flipper_lenght()),
            ("culmen_length_mm", penguin.get_culmen_lenght()),
            ("culmen_depth_mm", penguin.get_culmen_depth()),
            ("body_mass_g", penguin.get_body_mass()),
        ]

        for field,value in numeric_checks:
            if not isinstance(value,(float,int)):
                errors.append(f"{field} must be a numeric value.")
            elif value <= 0:
                errors.append(f"{field} must be strictly positive.")

        if errors:
            raise ValidationError("\n".join(errors))