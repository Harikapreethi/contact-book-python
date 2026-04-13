print("="*30)
print("       CONTACT BOOK     ")
print("="*30)
import psycopg2
conn = psycopg2.connect(
    dbname = "contact_book",
    user = "postgres",
    password = "Positive@17",
    host = "localhost",
    port = "5432"
)
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS contacts(
            id SERIAL PRIMARY KEY,
            name TEXT,
            country TEXT,
            country_code TEXT,
            phone TEXT
    )
""")
conn.commit()

while True :
    print("\n1. ADD")
    print("2. EDIT")
    print("3. VIEW")
    print("4. DELETE")
    print("5. EXIT")
    choice = input("PLEASE ENTER YOUR CHOICE IN GIVEN OPTIONS : ").strip()
    if choice == "1":
        name = input("Enter name : ")
        country = input("Enter your country : ")
        country_code = input("Enter your country code : ")
        phone = input("Enter phone number: ")
        if len(phone) > 10:
            print("INVALID PHONE NUMBER TRY AGAIN")
        else:
            cur.execute(
                "INSERT INTO contacts (name, country, country_code, phone) VALUES (%s, %s, %s, %s)",
                (name, country, country_code, phone)
            )
            conn.commit()
            print("CONTACT ADDED SUCCESSFULLY")
    elif choice == "2" :
        name = input("Enter name you want to edit : ")
        cur.execute(
            "UPDATE contacts SET name = %s, country = %s, country_code = %s, phone = %s WHERE name = %s",
            (name,country,country_code,phone)
        )
        conn.commit()

    elif choice == "3":
        cur.execute("SELECT * FROM contacts")
        rows = cur.fetchall()
        if len(rows) ==0 :
            print("NO CONTACTS FOUND")
        else:
            for row in rows :
                print(f"""
                ID: {row[0]}
                NAME: {row[1]}
                COUNTRY: {row[2]}
                COUNTRY CODE  : {row[3]}
                PHONE: {row[4]}""")
    elif choice == "4":
        name = input("Enter name to delete : ")
        cur.execute(
            "DELETE FROM contacts WHERE name = %s",
            (name,)
        )
        conn.commit()
    elif choice == "5":
        break
    else:
        print("INVALID CHOICE")
cur.close()
conn.close()