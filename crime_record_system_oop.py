class case:
    def __init__(self,case_id,title,location,date,officer):
        self.case_id=case_id
        self.title=title
        self.location=location
        self.date=date
        self.__status="Open"
        self.assigned_officer=officer

    def get_status(self):
        return self.__status 

    def update_status(self,new_status):
        valid=["Open","Under Investigation","Closed"]
        if new_status in valid:
            self.__status=new_status
            return True
        return False
    
    def display(self):
        print("\n---Case Details---")
        print(f"ID :{self.case_id}")
        print(f"Title:{self.title}")
        print(f"Status:{self.get_status()}")
        print(f"Location:{self.location}")
        print(f"Date:{self.date}")
        print(f"Officer:{self.assigned_officer}")

class Suspect:
    def __init__(self,suspect_id,name,age,case_id):
        self.suspect_id=suspect_id
        self.name=name
        self.age=age
        self.case_id=case_id
        self.__status="Wanted"

    def get_status(self):
        return self.__status

    def update_status(self,new_status):
        valid=["Wanted","Arrested","Released"]
        if new_status in valid:
            self.__status=new_status
            return True
        return False

    def display(self):
        print("\n---Suspect Details---")
        print(f"Suspect ID:{self.suspect_id}")      
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Status:{self.get_status()}")
        print(f"Case ID:{self.case_id}")


class CrimeRecordSystem:
    def __init__(self):
        self.cases=[]
        self.suspects=[]

    def register_case(self):
        title=input("Enter case title :")
        for c in self.cases:
            if c.title==title:
                print("Case already exists!")
                return

        location=input("Enter location :")
        officer=input("Enter Assigned officer :")
        date=input("Enter date (YYYY-MM-DD):")     

        case_id=f"CRM{len(self.cases)+1:03d}"
        new_case=case(case_id,title,location,date,officer)  
        self.cases.append(new_case) 
        print(f"Case registered! ID :{case_id}")

    def view_cases(self):
        if len(self.cases)==0:
            print("No caes found!")
            return 
        for c in self.cases:
            c.display()

    def add_suspect(self):
        name=input("Enter suspect name :")
        while True:
            try:
                age=int(input("Enter age :"))
                break
            except ValueError:
                print("Number only!")

        while True:
            case_id=input("Enter linked case ID :")
            found=None
            for c in self.cases:
                if c.case_id==case_id:
                    found=c
                    break
            if found is None:
                print("Invalid case ID!")
            else:
                break

        suspect_id=f"SUS{len(self.suspects)+1:03d}"   
        new_suspect=Suspect(suspect_id,name,age,case_id) 
        self.suspects.append(new_suspect)
        print(f"Suspect added! ID :{suspect_id}")   


    def view_suspects(self):
        if len(self.suspects)==0:
            print("Suspects Not found")
            return
        for s in self.suspects:
            s.display()

    def search_suspect(self):
        sus=input("Enter a suspect ID or name ")
        for s in self.suspects:
            if s.suspect_id==sus or s.name==sus:
                s.display()
                return
        
        print("Case Not Found!")
    
    def update_suspect_status(self):
        sus_id=input("Enter a suspect ID :")
        found=None
        for s in self.suspects:
            if s.suspect_id==sus_id:
                found=s
                break
        if found is None:
            print("Invalid suspect ID")    
            return
        
        new_status=input("Enter new status(Wanted/Arrested/Released) :")

        if found.update_status(new_status):
            print("Status updated!")
            if new_status=="Arrested":
                for c in self.cases:
                    if c.case_id==found.case_id:
                        if c.get_status()=="Open":
                            c.update_status("Under Investigation")
                            print(f"Case {c.case_id} auto updated!")
                            break
        else:
            print("Invalid status!")           

    def search_case(self):
        keyword=input("Enter case ID or title :")
        for c in self.cases:
            if c.case_id==keyword or c.title==keyword:
                c.display()
                return
        print("Case not found!")

    def update_case_status(self):
        case_id=input("Enter case ID :")
        for c in self.cases:
            if c.case_id==case_id:
                print(f"Current status:{c.get_status()}")     
                new_status=input("Enter a new status :")
                if c.update_status(new_status):
                    print("Status Updated!")
                else:
                    print("Inavlid Status!")      
                return
        print("Case not found!")            

    def case_summary(self):
        print("\n---Case Summary---")
        total_cases=len(self.cases)
        Open_cases=0
        closed_cases=0
        Investigation=0            

        for case in self.cases:
            if case.get_status()=="Open":
                Open_cases+=1
            elif case.get_status()=="Closed":
                closed_cases+=1
            elif case.get_status()=="Under Investigation":
                Investigation+=1    

        print(f"Total Cases    :{total_cases}")
        print(f"Open Cases     :{Open_cases}")
        print(f"Closed cases   :{closed_cases}" ) 
        print(f"Investigation  :{Investigation}")     


        print("\n---Suspect Summary---") 
        total=len(self.suspects)
        wanted=0
        arrested=0
        released=0

        for s in self.suspects:
            if s.get_status()=="Wanted":
                wanted+=1
            elif s.get_status()=="Arrested":
                arrested+=1
            elif s.get_status()=="Released":
                released+=1        

        print(f"Total Suspects :{total}")        
        print(f"Wanted         :{wanted}")
        print(f"Arrested       :{arrested}")
        print(f"Released       :{released}")  
            


    def save_data(self):
        with open("cases1.csv","w") as file:
            for case in self.cases:
                file.write(f"{case.case_id},{case.title},{case.location},{case.date},{case.get_status()},{case.assigned_officer}\n")

        with open("suspects1.csv","w") as file1:
            for sus in self.suspects:
                 file1.write(f"{sus.suspect_id},{sus.name},{sus.age},{sus.get_status()},{sus.case_id}\n")
            
    def load_data(self):
        try:
            with open("cases1.csv","r") as file:
                for line in file:
                    part=line.strip().split(",")
                    c=case(part[0],part[1],part[2],part[3],part[5])
                    c.update_status(part[4])
                    self.cases.append(c)
                    
        except FileNotFoundError:
            pass

        try:
            with open("suspects1.csv","r") as file1:
                for line in file1:
                    parts=line.strip().split(",")
                    s = Suspect(parts[0], parts[1], parts[2], parts[4])
                    s.update_status(parts[3]) 
                    self.suspects.append(s)
                       
        except FileNotFoundError:
            pass
                    
                    

system = CrimeRecordSystem()
system.load_data()

while True:
    print("\n--- Crime Record System ---")
    print("1.  Register Case")
    print("2.  View Cases")
    print("3.  Search Case")
    print("4.  Update Case Status")
    print("5.  Add Suspect")
    print("6.  View Suspects")
    print("7.  Search Suspect")
    print("8.  Update Suspect Status")
    print("9.  Case Summary")
    print("10. Save & Exit")

    while True:
        try:
            choice = int(input("Enter choice: "))
            if choice < 1 or choice > 10:
                print("Enter between 1 and 10!")
                continue
            break
        except ValueError:
            print("Numbers only!")

    if choice == 1:
        system.register_case()
    elif choice == 2:
        system.view_cases()
    elif choice == 3:
        system.search_case()
    elif choice == 4:
        system.update_case_status()
    elif choice == 5:
        system.add_suspect()
    elif choice == 6:
        system.view_suspects()
    elif choice == 7:
        system.search_suspect()
    elif choice == 8:
        system.update_suspect_status()
    elif choice == 9:
        system.case_summary()
    elif choice == 10:
        system.save_data()
        print("Saved! Goodbye!")
        break