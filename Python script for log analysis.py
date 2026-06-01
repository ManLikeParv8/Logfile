import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime
import os
#initialize variables
graph_ids = []
graph_counts = []
counter=0
#generate a timestamp
REPORT_TIME = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
#create a directory for the log file to be stored
output_folder="C15235_LOGS/"
os.makedirs(output_folder, exist_ok=True)
#define the filename with the timestamp
report_filename = output_folder + "visdata_log_{}.txt".format(REPORT_TIME)
#open the log file
open('analysis_log_02_Jan_2020.txt', 'r')
#dictionary
eventIDs={
    1102:{'count':0}, 4611:{'count':0}, 4624:{'count':0}, 4634:{'count':0},
    4648:{'count':0}, 4661:{'count':0}, 4662:{'count':0}, 4663:{'count':0},
    4672:{'count':0}, 4673:{'count':0}, 4688:{'count':0}, 4698:{'count':0}, 
    4699:{'count':0}, 4702:{'count':0}, 4703:{'count':0}, 4719:{'count':0}, 
    4732:{'count':0}, 4738:{'count':0}, 4742:{'count':0}, 4776:{'count':0},
    4798:{'count':0}, 4799:{'count':0}, 4985:{'count':0}, 5136:{'count':0},
    5140:{'count':0}, 5142:{'count':0}, 5156:{'count':0}, 5158:{'count':0}
}
#verify the author
print("Parvesh Rampersad - K2421074")
#feedback start
print("Beginning analysis of log file")
#reading the lines from the log file
for line in open('analysis_log_02_Jan_2020.txt', 'r'):
    counter=counter+1
    #counter iterates every 5000 lines so it doesn't spam too much. Counter displays the feedback progresss
    if counter%5000==0:
        print(counter)
    if counter%18946==0:
        print("Log file analysis complete")
    if "MATCHED Event ID: " in line:
        #sanitize matched event ID
        eventID = int(line.split("MATCHED Event ID: ")[1].strip())
        if eventID in eventIDs:
            #iterates the count by 1
            eventIDs[eventID]['count'] += 1

    elif "NO MATCHED Event ID: " in line:
    # NO matched Event ID count still gets incremented
        eventID = int(line.split("NO MATCHED Event ID: ")[1].strip())
        if eventID in eventIDs:
            #iterates the count by 1
            eventIDs[eventID]['count'] += 1
    else:
        pass

#open the log file and allow it to write
with open(report_filename, 'w') as f:
    for eventID in eventIDs:
        #overwrites the file by writing event id so text EVENT ID is displlayed
        f.write("Event ID ")
        #event ID is appended to the string and the count
        f.write(f"{eventID}: {eventIDs[eventID]['count']}\n")
print(eventIDs)


# Read the visdata report that you've just written
with open(report_filename, 'r') as f:
    for line in f:
        #removes the colon from Event ID
        parts = line.split("Event ID ")[1].split(": ")
        #saves the value of event ID as integer and count from the visdata log not the dictionary
        graph_ids.append(int(parts[0]))
        graph_counts.append(int(parts[1]))

#Bar chart
plt.title("Event log visual representation")
#X and Y axis name
plt.xlabel("count")
plt.ylabel('Event ID')
#Horizontal Bar graph
plt.barh(list(map(str, graph_ids)), graph_counts, color='green')
#show the barchart
plt.show()