#EmployeeIdentification.py


"""This program creates a class with 3 objects in a class Employee and then calls methods on that class."""

class Employee:
    """Employee class will be used to store employee information."""
    
    def __init__ (self, name, identification, month, day, year, sickdays = 0, vacationdays = 0):
        self.name = name
        self.identification = identification
        self.month = month
        self.day = day
        self.year = year
        self.sickdays = sickdays
        self.vacationdays = vacationdays
        
    @property
    def month(self):
        return self._month
    @month.setter
    def month(self, month):
        if not (1 <= month <= 12):
            raise ValueError(f"{month} must be 1-12.")
        self._month = month
    
    @property
    def day(self):
        return self._day
    @day.setter
    def day(self, day):
        if not (1 <= day <= 31):
            raise ValueError(f"{day} must be 1-31.")
        self._day = day    
    
    @property
    def year(self):
        return self._year
    @year.setter
    def year(self, year):
        if year <= 1900:
            raise ValueError(f"{year} must be greater than 1900.")
        self._year = year    
    
    @property
    def sickdays(self):
        return self._sickdays
    @sickdays.setter
    def sickdays(self, sickdays):
        if sickdays < 0:
            raise ValueError(f"{sickdays} must be greater than or equal to 0.")
        self._sickdays = sickdays    
    
    @property
    def vacationdays(self):
        return self._vacationdays
    @vacationdays.setter
    def vacationdays(self, vacationdays):
        if vacationdays < 0:
            raise ValueError(f"{vacationdays} must be 1-12")
        self._vacationdays = vacationdays    
        
    def __repr__(self):
        return(f"{self.name}, {self.identification}, {self.month}/{self.day}/{self.year}, {self.sickdays} sick days, {self.vacationdays} vacation days")

        
    def UseSickDay(self):
        self.sickdays = self.sickdays - 1
        
        

    def UseVacationDay(self):
        self.vacationdays = self.vacationdays - 1
        
       
        

employee1 = Employee("John Scott", 12345, 3, 15, 1990, 8, 10)        
employee2 = Employee("Sarah Smith", 67891, 9, 4, 1991, 3, 5)             
employee3 = Employee("Jill Summers", 23456, 1, 19, 1982, 4, 18) 

print(employee1)  
print()
print(employee2)
print()
print(employee3)
print()
print()
employee1.UseSickDay()
employee1.UseSickDay()
employee1.UseVacationDay()
print(employee1)
       
        
        
        
        
        
            
            