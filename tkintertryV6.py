#####################################################################################################
# ID MEMBERS ---- NAME
# 1201101864 ---- AFIF DZAKIRIN BIN MOHD AZLI
# 1201101705 ---- MOHAMAD RAZLAN NAZMI BIN RAMLI
# SUBJECT : TSN2101 OPERATING SYSTEM
# TUTORIAL : TT5L
# TOPIC : 1 (SIMULATION OF CPU SCHEDULING ALGORITHMS)
#####################################################################################################



import copy
from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox

def isNumber(num):
    if (num.isdigit() and int(num) > -1):
        return True
    else:
        return False

def countBurst(detail):
    totalBurst = 0
    for i in range(len(detail)):
        totalBurst += detail[i]["burstTime"]

    return totalBurst

def arrivaltime(detail):
    allarrivaltime= []
    temp = []
    for i in range(len(detail)):
        if detail[i]["processName"] != "-":
            if detail[i]["processName"] in temp:
                pass
            else:
                allarrivaltime.append((detail[i]["processName"],detail[i]["arvTime"]))
                temp.append(detail[i]["processName"])

    return allarrivaltime

def bursttime(detail):
    burstTime= []
    temp = []
    for i in range(len(detail)):
        if detail[i]["processName"] != "-":
            if detail[i]["processName"] in temp:
                pass
            else:
                burstTime.append((detail[i]["processName"],detail[i]["burstTime"]))
                temp.append(detail[i]["processName"])

    return burstTime

def SJFNon(detail,totalBurst):

    detail = sorted(detail, key=lambda i: i['arvTime'])

    temp1 = []
    for i in range(len(detail)):
        if (detail[i]["burstTime"] > 0 ):
            temp1.append(detail[i])
        
    chart = []
    count = 0
    while (count <= totalBurst):
        temp2 = []

        for i in range(len(temp1)):
            if (temp1[i]["arvTime"] <= count):
                temp2.append(temp1[i])
        
        if (len(temp2) == 1):

            for j in range(temp2[0]["burstTime"]):
                chart.append({"time": (j+count), "processName": temp2[0]["processName"]})

            count += temp2[0]["burstTime"]
            temp1.remove(temp2[0])

        elif(len(temp2) > 1):

            temp2 = sorted(temp2, key=lambda i: i['burstTime'])

            for j in range(temp2[0]["burstTime"]):
                chart.append({"time": (j+count), "processName": temp2[0]["processName"]})
                
            count += temp2[0]["burstTime"]
            temp1.remove(temp2[0])

        else:
            if (count == totalBurst):
                pass

            else:
                chart.append({"time": (count), "processName": "-"})
                # count += 1
                totalBurst += 1

            count += 1

    return chart

def priorityNon(detail,totalBurst):

    detail = sorted(detail, key=lambda i: i['arvTime'])


    temp1 = []
    for i in range(len(detail)):
        if (detail[i]["burstTime"] > 0 ):
            temp1.append(detail[i])
    

    chart = []
    count = 0
    while (count <= totalBurst):
        temp2 = []

        for i in range(len(temp1)):
            if (temp1[i]["arvTime"] <= count):
                temp2.append(temp1[i])

        if (len(temp2) == 1):

            for j in range(temp2[0]["burstTime"]):
                chart.append({"time": (j+count), "processName": temp2[0]["processName"]})

            count += temp2[0]["burstTime"]
            temp1.remove(temp2[0])

        elif(len(temp2) > 1):

            temp2 = sorted(temp2, key=lambda i: i['priority'])

            for j in range(temp2[0]["burstTime"]):
                chart.append({"time": (j+count), "processName": temp2[0]["processName"]})
                
            count += temp2[0]["burstTime"]
            temp1.remove(temp2[0])

        else:
            if (count == totalBurst):
                pass

            else:
                chart.append({"time": (count), "processName": "-"})
                #count += 1
                totalBurst += 1

            count += 1


    return chart

def roundRobin(detail,totalBurst):
    
    processData = copy.deepcopy(detail)
    detail = sorted(detail, key=lambda i: i['arvTime'])

    # processor = processName, arvTime, burstTime, priority
    # detail = all processor

    readyQueue = []
    ganttChart = []

    time = 0

    # calculate total time to know where to end
    totalTime = 0
    for i in range(len(processData)):
        totalTime += processData[i]["burstTime"]

    print(totalTime)
    #sort - all good
    allSorted = False
    while allSorted != True:
        allSorted = True
        for i in range(len(processData) - 1):
            if processData[i]["arvTime"] > processData[i+1]["arvTime"]:
                tempProcessData = copy.deepcopy(processData[i+1])
                processData[i+1] = copy.deepcopy(processData[i])
                processData[i] = copy.deepcopy(tempProcessData)
                allSorted = False

    print(processData)

    ongoingProcess = False
    processBurstTimeMoreThan3 = False

    currentTime = -1
    gCIndexCounter = -1
    rQIndexCounter = -1
    currentProcessDataIndex = -1

    tempBurstTime = -1

    finishedProcess = 0

    while finishedProcess != len(detail):

        currentTime += 1

        # add arrived  process in the ready queue
        for i in range(len(processData)):
            if processData[i]["arvTime"] == currentTime:
                readyQueue.append(copy.deepcopy(processData[i]))

        if tempBurstTime == 0:
            ongoingProcess = False
            if processBurstTimeMoreThan3 == True:
                readyQueue.append(copy.deepcopy(nextProcess))
            elif processBurstTimeMoreThan3 == False:
                finishedProcess += 1
                if finishedProcess == len(detail):
                    break


        if len(readyQueue) == 0:
            ganttChart.append(copy.deepcopy({"time": (currentTime), "processName": "-"}))

        elif len(readyQueue) != 0 and rQIndexCounter != len(readyQueue):

            if ongoingProcess == False:

                # reset variable 
                tempBurstTime = -1
                currentProcessDataIndex = -1

                rQIndexCounter += 1
                # nextProcess = readyQueue[rQIndexCounter]
                try:
                    nextProcess = copy.deepcopy(readyQueue[rQIndexCounter])

                    # get index of current process data in execution
                    for i in range(len(processData)):
                        if processData[i]["processName"] == nextProcess["processName"]:
                            currentProcessDataIndex = i

                    
                    if nextProcess["burstTime"] > 3:
                        tempBurstTime = 3
                        processBurstTimeMoreThan3 = True
                    else:
                        tempBurstTime = nextProcess["burstTime"]
                        processBurstTimeMoreThan3 = False

                    tempBurstTime -= 1
                    nextProcess["burstTime"] -= 1
                    processData[currentProcessDataIndex]["burstTime"] -= 1
                    ganttChart.append(copy.deepcopy({"time": (currentTime), "processName": readyQueue[rQIndexCounter]["processName"]}))

                    ongoingProcess = True

                except IndexError:
                    ganttChart.append(copy.deepcopy({"time": (currentTime), "processName": "-"}))
                    rQIndexCounter -= 1

            else:
                tempBurstTime -= 1
                nextProcess["burstTime"] -= 1
                processData[currentProcessDataIndex]["burstTime"] -= 1
                ganttChart.append(copy.deepcopy({"time": (currentTime), "processName": readyQueue[rQIndexCounter]["processName"]}))

        else:
            ganttChart.append(copy.deepcopy({"time": (currentTime), "processName": "-"}))

    return ganttChart

def Gantt_pg(xx,chart,k,allarrivaltime,allbursttime):
    lastt = chart[len(chart)-1]["time"]

    processes = []
    processes.append((chart[0]["processName"],chart[0]["time"]))

    curr = chart[0]["processName"]

    #if chart[0]["processName"] == "-":
    #    for i in range(len(chart)):
    #        if curr == chart[i]["processName"]:
    #            pass
    #        else:
    #            processes.append((chart[i]["processName"],chart[i]["time"]-1))
    #            curr = chart[i]["processName"]

    # else:
    for i in range(len(chart)):
        if curr == chart[i]["processName"]:
            pass
        else:
            processes.append((chart[i]["processName"],chart[i]["time"]))
            curr = chart[i]["processName"]

    # Create the Canvas widget
    canvas = tk.Canvas(xx, width=800, height=100)
    canvas.pack()

    # Set the horizontal scale (pixels per time unit)
    scale = 6.2

    # processes = [("P1", 0), ("P2", 2), ("P3", 4), ("P4", 6)]

    # Draw the Gantt chart
    x = 50

    print("---------")
    print(processes)
    print("---------")

    for name, start in processes:
        # Calculate the end time
        end = start 

        # Draw the bar representing the task
        canvas.create_rectangle(x, 50, x+scale*scale, 70, fill="#00bfff")

        # Add the process name and start time
        canvas.create_text(x+5, 55, anchor="nw", text=name)
        canvas.create_text(x, 70, anchor="nw", text=str(start))

        # Increment the x position for the next task
        x += scale * scale

    x += scale 
    canvas.create_text(x, 70, anchor="nw", text=str(lastt+1)) 

    cal_time(xx,chart,k,allarrivaltime,allbursttime)

def cal_time(xx,chart,k,allarrivaltime,allbursttime):
    endtime = []
    turnaround = []
    eachturnaround = []
    waittime = []
    eachwaittime = []
    temp = []
    chart.reverse()

    for i in range(len(chart)):
        if chart[i]["processName"] != "-":
            if chart[i]["processName"] in temp:
                pass
            else:
                endtime.append((chart[i]["processName"],chart[i]["time"]+1))
                temp.append(chart[i]["processName"])

    print("---------")
    print(chart)
    print("---------")
    print(endtime)


    temp = []
    for processA, timeA in endtime:
        for processB, timeB in allarrivaltime:
            if processA == processB:
                turnaround.append(timeA-timeB)
                eachturnaround.append((processA,(timeA-timeB)))

    print(turnaround)
    print(eachturnaround)

    araturnaround = (sum(turnaround)/int(k))

    print(araturnaround)


    temp = []
    for processA, timeA in eachturnaround:
        for processB, timeB in allbursttime:
            if processA == processB:
                waittime.append(timeA-timeB)
                eachwaittime.append((processA,(timeA-timeB)))

    print(waittime)
    print(eachwaittime)

    arawaittime = (sum(waittime)/int(k))

    print(arawaittime)


    Label(xx, text="Total Turnaround time : " + (str(sum(turnaround)))).place(x=250,y=200)
    Label(xx, text="Average Turnaround time : " + (str(araturnaround))).place(x=250,y=220)
    Label(xx, text="Total Waiting time : " + (str(sum(waittime)))).place(x=250,y=240)
    Label(xx, text="Average Waiting time : " + (str(arawaittime))).place(x=250,y=260)
    
#####################################################################################################
## GUI 

def SJF_pg(allProccesser,j,k,totalBurst):
    SJF = Tk()
    SJF.title("Scheduling Algorithms : " + j)
    SJF.geometry("800x600")

    chart = SJFNon(allProccesser,totalBurst)

    def to_mainMenu():
        SJF.destroy()
        main_pg()

    addProcessor_btn = Button(SJF, text = "Back to main menu", width= 30, command=to_mainMenu)
    addProcessor_btn.place(x=370,y=450)

    allarrivaltime = arrivaltime(allProccesser)
    allbursttime = bursttime(allProccesser)

    Gantt_pg(SJF,chart,k,allarrivaltime,allbursttime)

def priority_pg(allProccesser,j,k,totalBurst):
    priority = Tk()
    priority.title("Scheduling Algorithms : " + j)
    priority.geometry("800x600")

    chart = priorityNon(allProccesser,totalBurst)

    def to_mainMenu():
        priority.destroy()
        main_pg()

    addProcessor_btn = Button(priority, text = "Back to main menu", width= 30, command=to_mainMenu)
    addProcessor_btn.place(x=370,y=450)

    allarrivaltime = arrivaltime(allProccesser)
    allbursttime = bursttime(allProccesser)

    Gantt_pg(priority,chart,k,allarrivaltime,allbursttime)

def RR_pg(allProccesser,j,k,totalBurst):
    RR = Tk()
    RR.title("Scheduling Algorithms : " + j)
    RR.geometry("800x600")

    chart = roundRobin(allProccesser,totalBurst)

    def to_mainMenu():
        RR.destroy()
        main_pg()

    addProcessor_btn = Button(RR, text = "Back to main menu", width= 30, command=to_mainMenu)
    addProcessor_btn.place(x=370,y=450)

    allarrivaltime = arrivaltime(allProccesser)
    allbursttime = bursttime(allProccesser)

    Gantt_pg(RR,chart,k,allarrivaltime,allbursttime)

    

def processor_pg(j,k):
    processor = Tk()
    processor.title("Scheduling Algorithms : " + j)
    processor.geometry("800x600")

    def to_cal():
        allProccesser = []

        if k  == "3":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())}
                ]

        elif k == "4":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())}
                ]

        elif k == "5":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())}
                ]
 
        elif k == "6":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get()) and
                  isNumber(proces_arr6.get()) and isNumber(proces_burst6.get()) and isNumber(proces_prio6.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())},
                  {"processName": "P5","arvTime": int(proces_arr6.get()),"burstTime": int(proces_burst6.get()), "priority": int(proces_prio6.get())}
                ]

        elif k == "7":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get()) and
                  isNumber(proces_arr6.get()) and isNumber(proces_burst6.get()) and isNumber(proces_prio6.get()) and
                  isNumber(proces_arr7.get()) and isNumber(proces_burst7.get()) and isNumber(proces_prio7.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())},
                  {"processName": "P5","arvTime": int(proces_arr6.get()),"burstTime": int(proces_burst6.get()), "priority": int(proces_prio6.get())},
                  {"processName": "P6","arvTime": int(proces_arr7.get()),"burstTime": int(proces_burst7.get()), "priority": int(proces_prio7.get())}
                ]

        elif k == "8":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get()) and
                  isNumber(proces_arr6.get()) and isNumber(proces_burst6.get()) and isNumber(proces_prio6.get()) and
                  isNumber(proces_arr7.get()) and isNumber(proces_burst7.get()) and isNumber(proces_prio7.get()) and
                  isNumber(proces_arr8.get()) and isNumber(proces_burst8.get()) and isNumber(proces_prio8.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())},
                  {"processName": "P5","arvTime": int(proces_arr6.get()),"burstTime": int(proces_burst6.get()), "priority": int(proces_prio6.get())},
                  {"processName": "P6","arvTime": int(proces_arr7.get()),"burstTime": int(proces_burst7.get()), "priority": int(proces_prio7.get())},
                  {"processName": "P7","arvTime": int(proces_arr8.get()),"burstTime": int(proces_burst8.get()), "priority": int(proces_prio8.get())}
                ]

        elif k == "9":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get()) and
                  isNumber(proces_arr6.get()) and isNumber(proces_burst6.get()) and isNumber(proces_prio6.get()) and
                  isNumber(proces_arr7.get()) and isNumber(proces_burst7.get()) and isNumber(proces_prio7.get()) and
                  isNumber(proces_arr8.get()) and isNumber(proces_burst8.get()) and isNumber(proces_prio8.get()) and
                  isNumber(proces_arr9.get()) and isNumber(proces_burst9.get()) and isNumber(proces_prio9.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())},
                  {"processName": "P5","arvTime": int(proces_arr6.get()),"burstTime": int(proces_burst6.get()), "priority": int(proces_prio6.get())},
                  {"processName": "P6","arvTime": int(proces_arr7.get()),"burstTime": int(proces_burst7.get()), "priority": int(proces_prio7.get())},
                  {"processName": "P7","arvTime": int(proces_arr8.get()),"burstTime": int(proces_burst8.get()), "priority": int(proces_prio8.get())},
                  {"processName": "P8","arvTime": int(proces_arr9.get()),"burstTime": int(proces_burst9.get()), "priority": int(proces_prio9.get())}
                ]

        elif k == "10":
            if (  isNumber(proces_arr1.get()) and isNumber(proces_burst1.get()) and isNumber(proces_prio1.get()) and
                  isNumber(proces_arr2.get()) and isNumber(proces_burst2.get()) and isNumber(proces_prio2.get()) and
                  isNumber(proces_arr3.get()) and isNumber(proces_burst3.get()) and isNumber(proces_prio3.get()) and
                  isNumber(proces_arr4.get()) and isNumber(proces_burst4.get()) and isNumber(proces_prio4.get()) and
                  isNumber(proces_arr5.get()) and isNumber(proces_burst5.get()) and isNumber(proces_prio5.get()) and
                  isNumber(proces_arr6.get()) and isNumber(proces_burst6.get()) and isNumber(proces_prio6.get()) and
                  isNumber(proces_arr7.get()) and isNumber(proces_burst7.get()) and isNumber(proces_prio7.get()) and
                  isNumber(proces_arr8.get()) and isNumber(proces_burst8.get()) and isNumber(proces_prio8.get()) and
                  isNumber(proces_arr9.get()) and isNumber(proces_burst9.get()) and isNumber(proces_prio9.get()) and
                  isNumber(proces_arr10.get()) and isNumber(proces_burst10.get()) and isNumber(proces_prio10.get())):

                allProccesser = [
                  {"processName": "P0","arvTime": int(proces_arr1.get()),"burstTime": int(proces_burst1.get()), "priority": int(proces_prio1.get())},
                  {"processName": "P1","arvTime": int(proces_arr2.get()),"burstTime": int(proces_burst2.get()), "priority": int(proces_prio2.get())},
                  {"processName": "P2","arvTime": int(proces_arr3.get()),"burstTime": int(proces_burst3.get()), "priority": int(proces_prio3.get())},
                  {"processName": "P3","arvTime": int(proces_arr4.get()),"burstTime": int(proces_burst4.get()), "priority": int(proces_prio4.get())},
                  {"processName": "P4","arvTime": int(proces_arr5.get()),"burstTime": int(proces_burst5.get()), "priority": int(proces_prio5.get())},
                  {"processName": "P5","arvTime": int(proces_arr6.get()),"burstTime": int(proces_burst6.get()), "priority": int(proces_prio6.get())},
                  {"processName": "P6","arvTime": int(proces_arr7.get()),"burstTime": int(proces_burst7.get()), "priority": int(proces_prio7.get())},
                  {"processName": "P7","arvTime": int(proces_arr8.get()),"burstTime": int(proces_burst8.get()), "priority": int(proces_prio8.get())},
                  {"processName": "P8","arvTime": int(proces_arr9.get()),"burstTime": int(proces_burst9.get()), "priority": int(proces_prio9.get())},
                  {"processName": "P9","arvTime": int(proces_arr10.get()),"burstTime": int(proces_burst10.get()), "priority": int(proces_prio10.get())}
                ]
 
            else:
                messagebox.showinfo("Error","Please fill all the blank with number")

        if allProccesser != []:
            totalBurst = countBurst(allProccesser)

            if j == "Non Preemptive SJF" :
                processor.destroy()
                SJF_pg(allProccesser,j,k,totalBurst)

            elif j == "Non Preemptive Priority":
                processor.destroy()
                priority_pg(allProccesser,j,k,totalBurst)

            elif j == "Round Robin with Quantum 3":
                processor.destroy()
                RR_pg(allProccesser,j,k,totalBurst)

            else:
                messagebox.showinfo("Error","Please restart the system")
        else:
                messagebox.showinfo("Error","Please fill all the blank with number")


    Label(processor, text="Scheduling Algorithms : " + j).place(x=250,y=10)
    Label(processor, text="Please fill in the blank ").place(x=320,y=40)
    Label(processor, text="CPU ").place(x=200,y=70)
    Label(processor, text="Arrival Time").place(x=300,y=70)
    Label(processor, text="Burst Time").place(x=400,y=70)
    Label(processor, text="Priority").place(x=500,y=70)

    Label(processor, text="Note: if no Priority put '0' in the blank").place(x=200,y=360)

    if k == "3":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

    elif k == "4":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

    elif k == "5":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

    elif k == "6":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

        ## processor 6
        Label(processor, text="P5 ").place(x=200,y=200)
        proces_arr6 = Entry(processor, width=4)
        proces_arr6.place(x=300,y=200)
        proces_burst6 = Entry(processor, width=4)
        proces_burst6.place(x=400,y=200)
        proces_prio6 = Entry(processor, width=4)
        proces_prio6.place(x=500,y=200)

    elif k == "7":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

        ## processor 6
        Label(processor, text="P5 ").place(x=200,y=200)
        proces_arr6 = Entry(processor, width=4)
        proces_arr6.place(x=300,y=200)
        proces_burst6 = Entry(processor, width=4)
        proces_burst6.place(x=400,y=200)
        proces_prio6 = Entry(processor, width=4)
        proces_prio6.place(x=500,y=200)

        ## processor 7
        Label(processor, text="P6 ").place(x=200,y=220)
        proces_arr7 = Entry(processor, width=4)
        proces_arr7.place(x=300,y=220)
        proces_burst7 = Entry(processor, width=4)
        proces_burst7.place(x=400,y=220)
        proces_prio7 = Entry(processor, width=4)
        proces_prio7.place(x=500,y=220)

    elif k == "8":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

        ## processor 6
        Label(processor, text="P5 ").place(x=200,y=200)
        proces_arr6 = Entry(processor, width=4)
        proces_arr6.place(x=300,y=200)
        proces_burst6 = Entry(processor, width=4)
        proces_burst6.place(x=400,y=200)
        proces_prio6 = Entry(processor, width=4)
        proces_prio6.place(x=500,y=200)

        ## processor 7
        Label(processor, text="P6 ").place(x=200,y=220)
        proces_arr7 = Entry(processor, width=4)
        proces_arr7.place(x=300,y=220)
        proces_burst7 = Entry(processor, width=4)
        proces_burst7.place(x=400,y=220)
        proces_prio7 = Entry(processor, width=4)
        proces_prio7.place(x=500,y=220)

        ## processor 8
        Label(processor, text="P7 ").place(x=200,y=240)
        proces_arr8 = Entry(processor, width=4)
        proces_arr8.place(x=300,y=240)
        proces_burst8 = Entry(processor, width=4)
        proces_burst8.place(x=400,y=240)
        proces_prio8 = Entry(processor, width=4)
        proces_prio8.place(x=500,y=240)

    elif k == "9":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

        ## processor 6
        Label(processor, text="P5 ").place(x=200,y=200)
        proces_arr6 = Entry(processor, width=4)
        proces_arr6.place(x=300,y=200)
        proces_burst6 = Entry(processor, width=4)
        proces_burst6.place(x=400,y=200)
        proces_prio6 = Entry(processor, width=4)
        proces_prio6.place(x=500,y=200)

        ## processor 7
        Label(processor, text="P6 ").place(x=200,y=220)
        proces_arr7 = Entry(processor, width=4)
        proces_arr7.place(x=300,y=220)
        proces_burst7 = Entry(processor, width=4)
        proces_burst7.place(x=400,y=220)
        proces_prio7 = Entry(processor, width=4)
        proces_prio7.place(x=500,y=220)

        ## processor 8
        Label(processor, text="P7 ").place(x=200,y=240)
        proces_arr8 = Entry(processor, width=4)
        proces_arr8.place(x=300,y=240)
        proces_burst8 = Entry(processor, width=4)
        proces_burst8.place(x=400,y=240)
        proces_prio8 = Entry(processor, width=4)
        proces_prio8.place(x=500,y=240)

        ## processor 9
        Label(processor, text="P8 ").place(x=200,y=260)
        proces_arr9 = Entry(processor, width=4)
        proces_arr9.place(x=300,y=260)
        proces_burst9 = Entry(processor, width=4)
        proces_burst9.place(x=400,y=260)
        proces_prio9 = Entry(processor, width=4)
        proces_prio9.place(x=500,y=260)

    elif k == "10":

        ## processor 1
        Label(processor, text="P0 ").place(x=200,y=100)
        proces_arr1 = Entry(processor, width=4)
        proces_arr1.place(x=300,y=100)
        proces_burst1 = Entry(processor, width=4)
        proces_burst1.place(x=400,y=100)
        proces_prio1 = Entry(processor, width=4)
        proces_prio1.place(x=500,y=100)

        ## processor 2
        Label(processor, text="P1 ").place(x=200,y=120)
        proces_arr2 = Entry(processor, width=4)
        proces_arr2.place(x=300,y=120)
        proces_burst2 = Entry(processor, width=4)
        proces_burst2.place(x=400,y=120)
        proces_prio2 = Entry(processor, width=4)
        proces_prio2.place(x=500,y=120)

        ## processor 3
        Label(processor, text="P2 ").place(x=200,y=140)
        proces_arr3 = Entry(processor, width=4)
        proces_arr3.place(x=300,y=140)
        proces_burst3 = Entry(processor, width=4)
        proces_burst3.place(x=400,y=140)
        proces_prio3 = Entry(processor, width=4)
        proces_prio3.place(x=500,y=140)

        ## processor 4
        Label(processor, text="P3 ").place(x=200,y=160)
        proces_arr4 = Entry(processor, width=4)
        proces_arr4.place(x=300,y=160)
        proces_burst4 = Entry(processor, width=4)
        proces_burst4.place(x=400,y=160)
        proces_prio4 = Entry(processor, width=4)
        proces_prio4.place(x=500,y=160)

        ## processor 5
        Label(processor, text="P4 ").place(x=200,y=180)
        proces_arr5 = Entry(processor, width=4)
        proces_arr5.place(x=300,y=180)
        proces_burst5 = Entry(processor, width=4)
        proces_burst5.place(x=400,y=180)
        proces_prio5 = Entry(processor, width=4)
        proces_prio5.place(x=500,y=180)

        ## processor 6
        Label(processor, text="P5 ").place(x=200,y=200)
        proces_arr6 = Entry(processor, width=4)
        proces_arr6.place(x=300,y=200)
        proces_burst6 = Entry(processor, width=4)
        proces_burst6.place(x=400,y=200)
        proces_prio6 = Entry(processor, width=4)
        proces_prio6.place(x=500,y=200)

        ## processor 7
        Label(processor, text="P6 ").place(x=200,y=220)
        proces_arr7 = Entry(processor, width=4)
        proces_arr7.place(x=300,y=220)
        proces_burst7 = Entry(processor, width=4)
        proces_burst7.place(x=400,y=220)
        proces_prio7 = Entry(processor, width=4)
        proces_prio7.place(x=500,y=220)

        ## processor 8
        Label(processor, text="P7 ").place(x=200,y=240)
        proces_arr8 = Entry(processor, width=4)
        proces_arr8.place(x=300,y=240)
        proces_burst8 = Entry(processor, width=4)
        proces_burst8.place(x=400,y=240)
        proces_prio8 = Entry(processor, width=4)
        proces_prio8.place(x=500,y=240)

        ## processor 9
        Label(processor, text="P8 ").place(x=200,y=260)
        proces_arr9 = Entry(processor, width=4)
        proces_arr9.place(x=300,y=260)
        proces_burst9 = Entry(processor, width=4)
        proces_burst9.place(x=400,y=260)
        proces_prio9 = Entry(processor, width=4)
        proces_prio9.place(x=500,y=260)

        ## processor 10
        Label(processor, text="P9 ").place(x=200,y=280)
        proces_arr10 = Entry(processor, width=4)
        proces_arr10.place(x=300,y=280)
        proces_burst10 = Entry(processor, width=4)
        proces_burst10.place(x=400,y=280)
        proces_prio10 = Entry(processor, width=4)
        proces_prio10.place(x=500,y=280)

    else:
        messagebox.showinfo("Error","Please restart the system")

    cal_btn = Button(processor, text = "Next", width= 10, command=to_cal)
    cal_btn.place(x=200,y=380)
    
def main_pg():
    mainmenu = Tk()
    mainmenu.title('SIMULATION OF CPU SCHEDULING ALGORITHMS')
    mainmenu.geometry("800x600")

    def to_addProcessor():

        if algo_type.get() == "Choose":
            messagebox.showinfo("Error","Choose the right Type of Scheduling Algorithms")

        elif process_num.get() == "Choose":
            messagebox.showinfo("Error","Choose the right Number of processor")

        elif (algo_type.get() != "Choose" and process_num.get() != "Choose"):
            mainmenu.destroy()
            processor_pg(algo_type.get(),process_num.get())
        
        else :
            messagebox.showinfo("Error","Please restart the system")


    Label(mainmenu, text="Weclome to CPU SCHEDULING ALGORITHMS", font= ("Monotype Corsiva", 20)).place(x=140,y=170)


    Label(mainmenu, text="Type of Scheduling Algorithms : ").place(x=250,y=360)

    algo_type = StringVar()
    algo_type.set("Choose")
    algo_list = OptionMenu(mainmenu, algo_type, "Non Preemptive SJF", "Non Preemptive Priority","Round Robin with Quantum 3")
    algo_list.place(x=440,y=355)

    Label(mainmenu, text="Number of processor : ").place(x=300,y=400)

    process_num = StringVar()
    process_num.set("Choose")
    process_list = OptionMenu(mainmenu, process_num, "3","4","5","6","7","8","9","10")
    process_list.place(x=440,y=400)

    addProcessor_btn = Button(mainmenu, text = "Next", width= 10, command=to_addProcessor)
    addProcessor_btn.place(x=370,y=450)

main_pg()

mainloop()