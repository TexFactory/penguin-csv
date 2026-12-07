import os
import csv
from domain.entities import Penguin
from domain.exceptions import RepositoryError

class PengiunRepo:
    HEADER = "species,flipper_length_mm,culmen_length_mm,culmen_depth_mm,body_mass_g,island,sex\n"
    FIELDNAMES = [
        'Species',
        'Culmen Length (mm)',
        'Culmen Depth (mm)',
        'Flipper Length (mm)',
        'Body Mass (g)',
        'Island',
        'Sex'

    ]

    def __init__(self,directory):
        self.__directory=directory
        self.__penguins=[]

    def get_all(self):
        return self.__penguins

    def set_all(self, penguins):
        self.__penguins = penguins

    def size(self):
        return len(self.__penguins)

    def get_available_files(self):
        """Lists all .csv files in the predefined directory (`print available_data`)."""
        try:
            return [f for f in os.listdir(self.__directory) if f.endswith(".csv")]
        except OSError as err:
            raise RepositoryError("Directory error!") from err

    def load_from_file(self,filename):
        filepath=os.path.join(self.__directory,filename)
        try:
            penguins=[]
            with open(filepath,"r") as file:
                lines=file.readlines()
                for line in lines[1:]:
                    line=line.strip()
                    if not line:
                        continue
                    species, flipper, culmen_len, culmen_dep, mass, island, sex = line.split(",")
                    p=Penguin(str(species),float(flipper),float(culmen_len),float(culmen_dep),float(mass),str(island),str(sex))
                    penguins.append(p)
                return penguins
        except (IOError,ValueError) as err:
            raise RepositoryError("File error!") from err

    def save_to_file(self,filename,penugins):
        filepath = os.path.join(self.__directory, filename)
        try:
            with open(filepath,"w") as file:
                file.write(self.HEADER)
                for p in penugins:
                    p_line = (
                    p.get_species() + ","
                    + str(p.get_flipper_lenght()) + ","
                    + str(p.get_culmen_lenght()) + ","
                    + str(p.get_culmen_depth()) + ","
                    + str(p.get_body_mass()) + ","
                    + p.get_island() + ","
                    + p.get_sex() + "\n"
                    )
                    file.write(p_line)
        except IOError as err:
            raise RepositoryError from err

    def create_clean_penguins_data(self):
        raw_path = os.path.join(self.__directory, "penguins.csv")
        try:
            clean_penguins=[]
            with open(raw_path,"r",encoding="utf-8-sig") as file:
                reader = csv.reader(file)
                headers = [h.strip() for h in next(reader)]
                col_indices=[headers.index(col) for col in self.FIELDNAMES]
                for lines in reader:
                    values=[lines[idx].strip() for idx in col_indices]
                    if any(v == "" or v.upper() == "NA" for v in values):
                        continue
                    sex = values[6].upper()
                    if sex not in {"MALE", "FEMALE"}:
                        continue
                    p=Penguin(
                        values[0].split(" ")[0],
                        float(values[1]),
                        float(values[2]),
                        float(values[3]),
                        float(values[4]),
                        values[5],
                        values[6],
                    )
                    clean_penguins.append(p)
                self.save_to_file("penguin_data.csv",clean_penguins)
        except (IOError) as err:
            raise RepositoryError("Error preparing penguins_data.csv!") from err



