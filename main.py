from service.csv_handler import CSVFileHandler
from service.validation_handler import ValidationHandler
from model.secret_santa import SecretSanta

def main():  
    employee_filename = input("Enter the CSV filename : ").strip()
    data = CSVFileHandler.readFile(employee_filename)
    
    if data:
        employee_columns = ['Employee_Name', 'Employee_EmailID']
        if not ValidationHandler.validate_structure(data, employee_columns):
            print("\nIncorrect data format.")
            return
    else:
        print("No data found or file does not exist.")
        return

    # last year's file input
    last_year_file = input("Enter the last year's file name: ").strip()
    last_year_data = []

    if last_year_file:
        last_year_data = CSVFileHandler.readFile(last_year_file)
        if last_year_data:
            last_year_columns = ['Employee_Name', 'Employee_EmailID', 'Secret_Child_Name', 'Secret_Child_EmailID']
            if not ValidationHandler.validate_structure(last_year_data, last_year_columns):
                print("\nIncorrect data format.")
                last_year_data = []
        else:
             print("File does not exist or is empty.")
    
    # Generate Result
    result = SecretSanta.assign_secret_santa(data, last_year_data)
    
    # Save result into file
    if result:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        destination_file = f"secret_santa_{timestamp}.csv"
        CSVFileHandler.writeFile(destination_file, result)
        print(f"Results data stored successfully in {destination_file}")
    else:
        print("Error while storing data into file. Please try again.")

if __name__ == "__main__":
    main()
