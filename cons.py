#This is python program about a information system that stores project data in a construction company.


Choice = 0
Leave = 0
Available_Workers = 0
Working_Workers = 0
Project_Details = []
All_Project_Codes = []
Ongoing_Projects_Codes = []
On_Hold_Project_Codes = []
Completed_Projects = []


#Functions


#Creating the Main menu


def MainMenu():
    print('\n                                                                                XYZ Company')
    print('                                                                                 Main Menu\n')
    print('\n1.  Add a new project to existing projects')
    print('\n2.  Remove a completed project from a existing projects')
    print('\n3.  Add new workers to available workers group')
    print('\n4.  Update details on ongoing projects')
    print('\n5.  Project Statistics')
    print('\n6.  Exit\n') 
    

#If user inputs a wrong number or a value for the Choice


def LChoice():
    global Choice
    while True:
        try:
            Choice = int(input('\n                                                                                                                                            Your Choice: '))
            if Choice > 6 or Choice < 1:
                print('\n   Please Enter a number from 1 to 6 !')
            else:
                break
        except ValueError:
            print('\n   Please Enter a number from 1 to 6 !')


#Creating the exit


def Exit():
    global Leave
    while True:
        Leave = 0
        Leave = str(input('\n    Do you really want to Exit ? (Yes/No) -  ')).lower()
        if Leave == 'yes' or Leave == 'no':
            break
        else:
            print('\n    Please enter "Yes" or "No" ')
        

#Adding a new project


def addproj():
    global Available_Workers, Working_Workers
    print('\n                                                                       XYZ Company - Add a new project')
    project_code = (input('\nProject Code (Enter "0" to Exit) - '))
    if project_code == '0':
        return
    if project_code in All_Project_Codes:
        print('\nA project with this code already exists!!')
        return   
    clients_name = input('\nClients Name - ')
    start_date = input('\nStart Date (dd/mm/yyyy) - ')
    end_date = input('\nExpected End date (dd/mm/yyyy) - ')
    num_workers = int(input('\nNumber of workers - '))
    project_status = input('\nProject status (ongoing, on hold, or completed) - ').lower()
    if input('\nDo you want to save the project (Yes/No) - ').lower() == 'yes':
        All_Project_Codes.append(project_code)
        Project_Details.append({
            'code': project_code,
            'client': clients_name,
            'start_date': start_date,
            'end_date': end_date,
            'workers': num_workers,
            'status': project_status
        })
        if project_status == 'ongoing' and num_workers <= Available_Workers:
            Ongoing_Projects_Codes.append(project_code)
            Working_Workers += num_workers
            Available_Workers -= num_workers
            print('\n\nProject Saved Successfully ! ')
        elif project_status == 'on hold':
            On_Hold_Project_Codes.append(project_code)
            Working_Workers += num_workers
            print('\n\nProject Saved Successfully ! ')
        elif project_status == 'completed':
            Completed_Projects.append(project_code)
            Available_Workers += num_workers
            print('\n\nProject Saved Successfully ! ')
        elif project_status == 'ongoing' and num_workers > Available_Workers:
            print('\nNot enough workers available !!')
        else:
            print('\nInvalid project status !')
            All_Project_Codes.remove(project_code)
            
    else:
        print('\nYou did not save your project !!')


def removeproj():
    global Available_Workers, Working_Workers
    print('\n                                                                    XYZ Company - Remove Completed Project')
    project_code = (input('\nProject Code (Enter "0" to Exit) - '))
    if project_code == '0':
        return
    if project_code in Ongoing_Projects_Codes:
        if input('\nDo you want to remove the project (Yes/No) - ').lower() == 'yes':
            Ongoing_Projects_Codes.remove(project_code)
            Completed_Projects.append(project_code)
            for project in Project_Details:
                if project['code'] == project_code:
                    Available_Workers += project['workers']
                    Working_Workers -= project['workers']
                    break
            print('\nProject Removed Successfully !')
        else:
            print('\nProject not removed !!')
    else:
        print('\nProject with this code does not exist !')


def add_new_workers():
    global Available_Workers
    print('\n                                                                        XYZ Company - Add new workers')
    num_workers = int(input('\nNumber of workers to add - '))
    if input('\nDo you want to add (Yes/No) - ').lower() == 'yes':
        Available_Workers += num_workers
        print('\nWorkers added successfully !!')
    else:
        print('\nNo workers added !!')


def projectStat():
    print('\n                                                                       XYZ Company - Project Statistics\n')
    print('\nNumber of ongoing projects -', len(Ongoing_Projects_Codes))
    print('\nNumber of completed projects -', len(Completed_Projects))
    print('\nNumber of on hold projects -', len(On_Hold_Project_Codes))
    print('\nNumber of available workers to assign -', Available_Workers,'\n')
    Add_Project = str(input('\nDo you want to add a project (Yes/No) ? -  ')).lower()
    if Add_Project == 'yes':
        addproj()
    else:
        return
    

#Main Program


while True:   
    MainMenu()
    LChoice()
    if Choice == 6:
        Exit()
        if Leave == 'yes':
            break
    elif Choice == 1:
        addproj()
    elif Choice == 2:
        removeproj()
    elif Choice == 5:
        projectStat()
    elif Choice == 3:
        add_new_workers()
    
        























        
