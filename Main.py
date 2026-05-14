import datetime
from collections import deque
import json


class Medicine:

    LOW_STOCK_LIMIT = 5

    def __init__(self, name, dosage, frequency, stock, expiry):

        self.name = name.strip()
        self.dosage = dosage.strip()
        self.frequency = frequency.strip()
        self.stock = stock
        self.expiry = expiry.strip()

        self.dose_times = []

    def _expiry_date(self):
        return datetime.datetime.strptime(self.expiry, "%d-%m-%Y").date()

    def is_expired(self):
        return self._expiry_date() < datetime.date.today()

    def is_low_stock(self):
        return self.stock < self.LOW_STOCK_LIMIT

    def days_until_expiry(self):

        remaining_days = (
            self._expiry_date() - datetime.date.today()
        ).days

        return  remaining_days

    def take_dose(self):

        if self.is_expired():
            print(f"\n❌ {self.name} is expired — cannot take dose.")
            return False

        if self.stock <= 0:
            print(f"\n❌ No stock available for {self.name}.")
            return False

        self.stock -= 1

        timestamp = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

        self.dose_times.append(timestamp)

        print(
            f"\n✅ Dose taken successfully!"
            f"\n   Medicine  : {self.name}"
            f"\n   Remaining : {self.stock} pills"
            f"\n   Expires in: {self.days_until_expiry()} days"
        )

        if self.is_low_stock():
            print(f"\n⚠️ Only {self.stock} pills left — refill soon!")

        return True

    def get_status(self):
        if self.is_expired():
            return "❌ EXPIRED"
        
        if self.stock == 0:
            return "❌ OUT OF STOCK"
        
        if self.is_low_stock():
            return f"⚠️ LOW STOCK — only {self.stock} pills left"
        
        return "✅ OK"

    def __str__(self):

        return (
            f"\n{'=' * 50}\n"
            f"  💊 {self.name}\n"
            f"  Dosage     : {self.dosage}\n"
            f"  Frequency  : {self.frequency}\n"
            f"  Stock      : {self.stock} pills\n"
            f"  Expiry     : {self.expiry}\n"
            f"  Status     : {self.get_status()}\n"
            f"{'=' * 50}"
        )


class Patients:

    def __init__(self, name, age):

        self.name = name.strip()
        self.age = age

        self.medicines = []
        self.symptoms = set()

        self.dose_log = deque(maxlen=10)


    def add_medicine(self, medicine):

        if self.get_medicine(medicine.name):

            print(f"\n❌ {medicine.name} already exists.")
            return

        self.medicines.append(medicine)

        print(f"\n✅ {medicine.name} added successfully.")

        if medicine.is_expired():
            print(f"⚠️ Warning — {medicine.name} is already expired!")


    def get_medicine(self, name):

        target = name.lower().strip()

        for medicine in self.medicines:

            if medicine.name.lower() == target:
                return medicine

        return None


    def remove_medicine(self, name):

        medicine = self.get_medicine(name)

        if medicine is None:
            print(f"\n❌ {name} not found.")
            return

        self.medicines.remove(medicine)

        print(f"\n✅ {name} removed successfully.")


    def log_symptom(self, symptom):

        cleaned_symptom = symptom.strip().lower()

        if cleaned_symptom in self.symptoms:

            print(f"\n⚠️ '{symptom}' already logged.")
            return

        self.symptoms.add(cleaned_symptom)

        print(f"\n✅ Symptom '{symptom}' logged.")


    def take_dose(self, medicine_name):

        medicine = self.get_medicine(medicine_name)

        if medicine is None:
            print(f"\n❌ {medicine_name} not found.")
            return

        success = medicine.take_dose()

        if not success:
            return

        self.dose_log.append(
            {
                "medicine": medicine.name,
                "timestamp": datetime.datetime.now().strftime(
                    "%d/%m/%Y %H:%M"
                )
            }
        )

    
    def report(self):

        print("=" * 50)
        print("🏥 PATIENT REPORT")
        print("=" * 50)

        print(f"{'Name':<12}: {self.name}")
        print(f"{'Age':<12}: {self.age}")

        symptoms_text = (
            ", ".join(sorted(self.symptoms))
            if self.symptoms
            else "None"
        )

        print(f"{'Symptoms':<12}: {symptoms_text}")

        print("=" * 50)

        print(f"\n💊 MEDICINES ({len(self.medicines)})")

        print("=" * 50)

        if not self.medicines:
            print("No medicines added.")

        for medicine in self.medicines:
            print(medicine)

        print("=" * 50)

        print("🕒 DOSE HISTORY (Last 10)")
        print("-" * 50)

        if not self.dose_log:
            print("No doses taken yet.")

        else:

            for i, entry in enumerate(self.dose_log, start=1):

                print(
                    f"{i}. "
                    f"{entry['medicine']:<15} → "
                    f"{entry['timestamp']}"
                )

        print("-" * 50)


    def __str__(self):

        symptoms_text = (
            ", ".join(sorted(self.symptoms))
            if self.symptoms
            else "None"
        )

        return (
            f"\n{self.name} | "
            f"Age : {self.age} | "
            f"Medicines : {len(self.medicines)} | "
            f"Symptoms : {symptoms_text}"
        )


class Tracker:
    
    def __init__(self, filename = "Meditrack.json"):

        self.patients = {}
        self.filename = filename


    def add_patient(self,name,age):
        
        if name in self.patients:
            print(f"Patient with name {name} already exists.")
            return
        
        self.patients[name] = Patients(name,age)

        print("Patient added successfully.")


    def get_patient(self,name):
        return self.patients.get(name.strip(), None)
    
    
    def serialize_medicines(self,medicine):

        return {
            "name" : medicine.name,
            "dosage" : medicine.dosage,
            "frequency" : medicine.frequency,
            "stock" : medicine.stock,
            "expiry" : medicine.expiry,
            "dose_times" : list(medicine.dose_times)
        }
    

    def serialize_patients(self,patient):

        return {
            "name" : patient.name,
            "age" : patient.age,
            "medicines" : [self.serialize_medicines(m) for m in patient.medicines],
            "symptoms" : list(patient.symptoms),
            "dose_log" : list(patient.dose_log)
        }
    
    def safe_save(self,data):
        try:
            with open(self.filename,"w") as f:
                json.dump(data, f, indent = 4)

        except OSError as e:
            print(f"File write error: {e}")

        except TypeError as e:
            print(f"Serialization error: {e}")

        except Exception as e:
            print(f"Unexpected error while saving: {e}")

    
    def save(self):
        processed_data = {name: self.serialize_patients(patient) for name, patient in self.patients.items()}

        self.safe_save(processed_data)


    def safe_load(self):
        try:
            with open(self.filename,"r") as f:
                data = json.load(f)
                return data
            
        except FileNotFoundError:
            print("File not found.")
            return {}
    
        except json.JSONDecodeError:
            print(f"⚠️ file corrupted. Resetting.")
            return {}
    
        except Exception as e:
            print(f"Error loading File : {e}")
            return {}
        
    
    def load(self):

        data = self.safe_load()

        for name,pdata in data.items():
            patient = Patients(pdata["name"], pdata["age"])

            for mdata in pdata["medicines"]:
                medicine = Medicine(mdata["name"], mdata["dosage"], mdata["frequency"], mdata["stock"], mdata["expiry"])

                patient.medicines.append(medicine)

            patient.symptoms = set(pdata["symptoms"])

            patient.dose_log = deque(pdata["dose_log"], maxlen=10)

            self.patients[name] = patient


    def check_all_expiring(self):

        for patient in self.patients.values():
            for medicine in patient.medicines:
                if 0 <= medicine.days_until_expiry() <= 30:  
                    print(f"{patient.name} : {medicine}")


    def check_all_low_stock(self):

        for patient in self.patients.values():
            for medicine in patient.medicines:
                if medicine.is_low_stock():
                    print(f"{patient.name} : {medicine}")


    def __str__(self):
        return f"MediTrack | Total patients : {len(self.patients)}"



# =============== MAIN ===============

def patient_menu(patient, tracker):
    while True:
        print("=" * 50)

        print("PATIENT MENU")

        print("=" * 50)

        print("1. Add Medicine.")
        print("2. Remove Medicine.")
        print("3. Take Dose.")
        print("4. Log Symptom.")
        print("5. View Report.")
        print("6. View Dose History.")
        print("7. Back to Main Menu.")

        print("=" * 50)

        try:
            choice = int(input("Enter choice: ").strip())

        except ValueError:
            print("Numbers only.")
            continue


        if choice == 1:
            try:
                name = input("Medicine name: ").strip()

                if not name:
                    print("Medicine name cannot be empty.")
                    continue

                dosage = input("Dosage: ").strip()

                if not dosage:
                    print("Dosage cannot be empty.")
                    continue

                frequency = input("Frequency: ").strip()

                if not frequency:
                    print("Frequency cannot be empty.")
                    continue

                stock = int(input("Stock: ").strip())

                if not stock:
                    print("Stock cannot be empty.")
                    continue

                expiry = input("Expiry (DD-MM-YYYY): ").strip()

                if not expiry:
                    print("Expiry date cannot be empty.")
                    continue

                medicine = Medicine(name, dosage, frequency, stock, expiry)

                patient.add_medicine(medicine)


            except Exception as e:
                print(f"Unexpected error : {e}")

            
            tracker.save()


        elif choice == 2:
            medicine = input("Enter the name of the medicine that you want to remove: ").strip()

            if not medicine:
                print("Medicine name cannot be empty.")
                continue

            patient.remove_medicine(medicine)

            tracker.save()


        elif choice == 3:
            medicine_name = input("Enter the name of the medicine: ").strip()

            if not medicine_name:
                print("Medicine name cannot be empty.")
                continue

            patient.take_dose(medicine_name)

            tracker.save()


        elif choice == 4:
            symptom = input("Enter the symptom of the patient: ").strip()

            if not symptom:
                print("Symptom cannot be empty.")
                continue

            patient.log_symptom(symptom)

            tracker.save()


        elif choice == 5:
            patient.report()
            tracker.save()

        
        elif choice == 6:

            print("=" * 50)
            print("DOSE HISTORY")
            print("=" * 50)


            for i, entry in enumerate(patient.dose_log, start=1):
                print(f"{i}. {entry['medicine']} → {entry['timestamp']}")


        elif choice == 7:
            print("Returning to main menu.")
            break


        else:
            print("Invalid choice.")
            continue


def main():
    tracker = Tracker()

    tracker.load()

    while True:
        print("=" * 50)
        print("💊 MEDITRACK")
        print("=" * 50)
        print("1. Add Patient")
        print("2. Select Patient")
        print("3. Check Low Stock")
        print("4. Check Expiring Soon")
        print("5. Exit")
        print("=" * 50)
        
        try:
            choice = int(input("Enter choice: ").strip())

        except ValueError:
            print("Numbers only.")
            continue

        if choice == 1:
            name = input("Enter the name of the patient: ").strip()

            if not name:
                print("Name cannot be empty.")
                continue

            try:
                age = int(input("Enter the age of the patient: "))

                if not age:
                    print("Age cannot be empty.")
                    continue

                if age < 0:
                    print("Age cannot be negative.")
                    continue

            except ValueError:
                print("age should be a number only.")
                continue

            tracker.add_patient(name,age)
            tracker.save()


        elif choice == 2:

            name = input("Enter the name of the patient you want to select: ").strip()
            patient = tracker.get_patient(name)

            if patient is None:
                print(f"Patient with name {name} does not exist.")
                continue

            patient_menu(patient,tracker)

            tracker.save()

              
        elif choice == 3:
            print("=" * 50)
            print("LOW STOCK MEDICINES")
            print("=" * 50)

            tracker.check_all_low_stock()

            print("=" * 50)


        elif choice == 4:
            print("=" * 50)
            print("ALL EXPIRING MEDICINES")
            print("=" * 50)

            tracker.check_all_expiring()

            print("=" * 50)
            

        elif choice == 5:
            print("Exiting the app.")
            tracker.save()
            break

        
        else:
            print("Invalid choice.")
            continue

        again = input("\nDo you want to perform another action(yes/no): ").strip().lower()

        if again != "yes":
            print("Exiting the app.")
            tracker.save()
            break


if __name__ == "__main__":
    main()

