import os
import shutil
import time
desktop_pfad=os.path.join(os.environ["USERPROFILE"], "OneDrive", "Desktop")
archiv_pfad=os.path.join(desktop_pfad, "Langzeit_Archiv")
spiele_pfad=os.path.join(desktop_pfad, "Spiele_und_Apps")
bilder_pfad=os.path.join(desktop_pfad, "Bilder")
doku_pfad=os.path.join(desktop_pfad, "Dokumente")
EIN_JAHR_IN_SEKUNDEN=365*24*60*60
jetzt=time.time()
print(f"Ich suche auf dem Desktop unter:{desktop_pfad}")
for ordner in[archiv_pfad, spiele_pfad, bilder_pfad, doku_pfad]:
    if not os.path.exists(ordner):
        os.makedirs(ordner)
print("START: Cleaner V1.1 laeuft...")
for dateiname in os.listdir(desktop_pfad):
    datei_pfad=os.path.join(desktop_pfad, dateiname)
    if os.path.isdir(datei_pfad) or dateiname=="main.py":
        continue
    if dateiname.lower().endswith((".lnk", ".url", ".exe")):
        ziel = os.path.join(spiele_pfad, dateiname)
        if not os.path.exists(ziel):
            shutil.move(datei_pfad, ziel)
            print(f"App gesichert: {dateiname}")
        continue
    alter_sekunden = os.path.getmtime(datei_pfad)
    if (jetzt - alter_sekunden) > EIN_JAHR_IN_SEKUNDEN:
        ziel = os.path.join(archiv_pfad, dateiname)
        if not os.path.exists(ziel):
            shutil.move(datei_pfad, ziel)
            print(f"Archiviert: {dateiname}")
        continue
    extension=dateiname.lower().split(".")[-1]
    if extension in ["jpg", "jpeg", "png", "gif", "svg"]:
        ziel_ordner=bilder_pfad
    elif extension in["pdf", "docx", "txt", "xlsx", "pptx", "odt", "ods", "odp"]:
        ziel_ordner=doku_pfad
    else:
        continue
    ziel=os.path.join(ziel_ordner, dateiname)
    if not os.path.exists(ziel):
        shutil.move(datei_pfad, ziel)
        print(f"Sortiert: {dateiname}")
print("FERTIG!")

    



