from pathlib import Path
from urllib.request import urlretrieve

folder = Path(__file__).resolve().parent
url = "https://raw.githubusercontent.com/hflabs/city/master/city.csv"
urlretrieve(url, folder / "data/source.csv")
print("Исходный CSV скачан")
