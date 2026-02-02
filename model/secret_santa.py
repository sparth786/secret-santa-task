from typing import List, Dict, Any
import random
import copy

class SecretSanta:
    """
    Model class to handle Secret Santa logic.
    """
    
    @staticmethod
    def assign_secret_santa(employees_list: List[Dict[str, Any]], last_year_data: List[Dict[str, Any]] = None) -> List[Dict[str, str]]:
        """
        Assigns Secret Santas to employees based on constraints.
        
        Constraints:
        1. An employee cannot choose themselves.
        2. An employee cannot be assigned the same child as last year.
        3. Each employee has exactly one child.
        4. Each child has exactly one Santa.
        
        Args:
            employees_list (List[Dict[str, Any]]): List of current employees.
            last_year_data (List[Dict[str, Any]], optional): List of last year's assignments.
            
        Returns:
            List[Dict[str, str]]: A list of dictionaries with assignment details.
        """
        if not employees_list:
            return []

        previous_year_result = set()
        if last_year_data:
            for entry in last_year_data:
                santa = entry.get('Employee_EmailID')
                child = entry.get('Secret_Child_EmailID')
                if santa and child:
                    previous_year_result.add((santa, child))

        childrens = list(employees_list)
        
        # Try to find a valid assignment by shuffling
        while True:
            random.shuffle(childrens)
            
            is_valid = True
            current_assignments = []
            
            for i, current_santa in enumerate(employees_list):
                currentChild = childrens[i]
                
                # An employee cannot choose themselves
                if current_santa['Employee_EmailID'] == currentChild['Employee_EmailID']:
                    is_valid = False
                    break
                
                # An employee cannot be assigned the same child as last year
                if (current_santa['Employee_EmailID'], currentChild['Employee_EmailID']) in previous_year_result:
                    is_valid = False
                    break
                
                current_assignments.append({
                    'Employee_Name': current_santa['Employee_Name'],
                    'Employee_EmailID': current_santa['Employee_EmailID'],
                    'Secret_Child_Name': currentChild['Employee_Name'],
                    'Secret_Child_EmailID': currentChild['Employee_EmailID']
                })
            
            if is_valid:
                return current_assignments
