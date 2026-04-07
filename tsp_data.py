# Słownik z instancjami problemu TSP.
# Każdy element listy to krotka (X, Y) reprezentująca współrzędne jednego miasta.
# Indeks na liście to numer miasta (Miasto 0, Miasto 1, itd.)

tsp_instances = {
    "test_maly_zbior": [
        (0, 0),    # Miasto 0 (Start)
        (2, 5),    # Miasto 1
        (5, 2),    # Miasto 2
        (8, 8),    # Miasto 3
        (1, 9)     # Miasto 4
    ],
    "test_kwadrat_z_srodkiem": [
        (0, 0),    # Rogi kwadratu
        (0, 10),
        (10, 10),
        (10, 0),
        (5, 5)     # Środek
    ],
    "test_linia_prosta": [
        (0, 0), (0, 2), (0, 4), (0, 6), (0, 8)
    ]
}