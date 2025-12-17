password = int(input("type your password: "))

if password == 123:
    import sqlite3

    DB_NAME = 'AnimalKingdom.db'

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    sql_script = """
    DROP TABLE IF EXISTS Animals;
    CREATE TABLE Animals (ID INTEGER PRIMARY KEY, Назва_звіра TEXT NOT NULL, Тип_звіра TEXT NOT NULL);
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Лев', 'Ссавець');
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Крокодил', 'Плазун');
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Орел', 'Птах');
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Морська черепаха', 'Плазун');
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Мавпа', 'Ссавець');
    INSERT INTO Animals (Назва_звіра, Тип_звіра) VALUES ('Вовк', 'Ссавець');
    UPDATE Animals SET Назва_звіра = 'Сокіл' WHERE Назва_звіра = 'Орел';
    """
    cursor.executescript(sql_script)
    conn.commit()


    cursor.execute("SELECT ID, Назва_звіра, Тип_звіра FROM Animals")
    all_animals = cursor.fetchall()

    print("--- УСІ ТВАРИНИ В БАЗІ ДАНИХ 'AnimalKingdom' ---")
    print(f"{'ID':<4} | {'Назва звіра':<20} | {'Тип звіра':<10}")
    print("-" * 38)

    for row in all_animals:
        # row[0] = ID, row[1] = Назва_звіра, row[2] = Тип_звіра
        print(f"{row[0]:<4} | {row[1]:<20} | {row[2]:<10}")

    conn.close()

    print("________________________________________________")
    print("--- КЛАСИ Вовк ---")

    class Вовк:
        def __init__(self, назва, статус):
            self.назва = назва
            self.статус = статус
        def info(self):
            print(self.назва, self.статус)
        def __str__(self):
             return f"Вовк: {self.назва}, Статус: {self.статус}"

    first_Вовк = Вовк("Вовк1", "учасник зграї")
    second_Вовк = Вовк("Вовк2", "лідер зграї")
    print(first_Вовк.назва)
    print(first_Вовк.статус)
    print(second_Вовк.назва)
    print(second_Вовк.статус)
else:
    print("You can't login!")
