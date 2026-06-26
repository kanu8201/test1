import pandas as pd
def spacefile():
    x = pd.read_excel("D:\Python_programs\Space Chatbot\ArtificialSatellite.xlsx")
    return x

c = spacefile()
print(c)