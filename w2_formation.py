pilots = {"Viper": 850.3, "Cobra": 420.0, "Eagle": 310.5,
          "Hawk": 1205.8, "Ghost": 95.2, "Raven": 640.0}
week_sorties = ["Viper", "Hawk", "Cobra", "Viper", "Eagle",
                "Hawk", "Viper", "Cobra", "Hawk", "Viper"]

total_sortie = len(week_sorties)

sortie_viper = week_sorties.count("Viper")
sortie_cobra = week_sorties.count("Cobra")
sortie_eagle = week_sorties.count("Eagle")
sortie_hawk = week_sorties.count("Hawk")
sortie_per_pilot = {"Viper": sortie_viper, "Cobra": sortie_cobra, "Eagle": sortie_eagle, "Hawk": sortie_hawk}

pilots_set = set(pilots)
flight_pilots = set(week_sorties)
free_pilots = pilots_set - flight_pilots

next_week_4ships = ("Hawk", "Viper", "Cobra", "Ghost")

pilots["Viper"] = pilots["Viper"] + sortie_viper * 1.5


print(f"총 소티: {total_sortie}회")
print(f"소티 수 : {sortie_per_pilot}")
print(f"비행 인원: {len(flight_pilots)}명")
print(f"미비행: {free_pilots}")
print(f"다음 주 편대: 편대장 {next_week_4ships[0]} / 4번기 {next_week_4ships[-1]}")
print(f"Viper 누적: {pilots['Viper']} hr")