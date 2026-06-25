import os
import srt
from functions import *

print("This is a simple programme to displace mismatching subtitles.")

path = None
dir = None
files = []


while path == None:
    print()
    path = input("Enter the path to the subtitle file (or type 'quit' or 'exit' to exit): ")

    if path.lower() == "quit" or path.lower() == "exit": # Check if the user wants to exit
        exit()

    if os.path.isfile(path): # Check if the path is a file
        dir, filename = os.path.split(path)

        if testsrt(filename): # Check if the file is a subtitle file
            print("Subtitle file found.")
            files.append(filename) # Add the file to the list of files to be displaced

        else: # Check if the file is not a subtitle file
            print("The file is not a subtitle file (ends with .srt). Please try again.")
            path = None # Reset the path to None to prompt the user again

    elif os.path.isdir(path): # Check if the path is a directory

        for file in os.listdir(path): # Iterate through the files in the directory

            if testsrt(file):
                files.append(file) # Add the file to the list of files to be displaced if it is a subtitle file

        if len(files) == 0: # Check if any subtitle files were found in the directory
            print("No subtitle files found in the directory. Please try again.")
            path = None

        else:
            print(f"Found {len(files)} subtitle files in the directory. Displacing time will be applied to all of them.")

    elif not os.path.exists(path): # Check if the path does not exist
        print("The file does not exist. Please try again.")
        path = None
    
    else: # Check if an unknown error occurred
        print("An unknown error occurred. Please try again.")
        path = None


if os.path.isdir(path): # Check if the path is a directory, and set the dir variable to the path
    dir = path
    dispath = dir + "displaced" # Set the path for the displaced files to be in a subdirectory called "displaced" in the same directory as the original files


elif os.path.isfile(path): # Check if the path is a file, and set the dir variable and filename variables to the directory and filename of the file
    dir, filename = os.path.split(path)
    dispath = dir + "/displaced" # Set the path for the displaced file to be in a subdirectory called "displaced" in the same directory as the original file

print(f"Displaced files will be saved in the directory: {dispath}")

if not os.path.exists(dispath): # Check if the displaced directory does not exist, and create it if it does not exist
    os.mkdir(dispath)

inp = None
while inp == None:
    inp = input("Would you like to displace the text forwards (Y) or backwards (n)? (Y/n): ")
    if inp.lower() == "y":
        direction = True
    elif inp.lower() == "n":
        direction = False
    else:
        print("This is not a valid directional choice")
        inp = None

while True: # Prompt the user for the time offset until a valid time offset is entered or the user chooses to exit
    timeoffset = input("Enter the time offset in the format HH:MM:SS,mmm (e.g. 00:01:30,500 for 1 minute, 30 seconds and 500 milliseconds): ")
    if timeoffset.lower() == "quit" or timeoffset.lower() == "exit":
        exit()
    else:
        try:
            srt.srt_timestamp_to_timedelta(timeoffset)
            break
        except ValueError:
            print("Invalid time offset format. Please try again.")


for file in files: # Iterate through the list of files to be displaced
    disfilename = addtag(file) # Add the "_displaced" tag to the filename of the displaced file
    disfilepath = os.path.join(dispath, disfilename) # Set the path for the displaced file to be in the displaced subdirectory with the new filename

    if os.path.exists(disfilepath): # Check if the displaced file already exists, and prompt the user to overwrite or skip if it does
        choice = input(f"The file {disfilename} already exists. Do you want to overwrite it? (Y/n): ")

        if choice.lower() == "y" or choice == "":
            print(f"Overwriting {disfilename}.")
        
        elif choice.lower() == "n":
            print(f"Skipping {disfilename}.")
            continue

        else:
            print(f"Invalid choice. Skipping {disfilename}.")
            continue

    text = list(srt.parse(open(os.path.join(dir, file), "r").read()))
    distext = displacefile(text, timeoffset, direction)

    with open(disfilepath, "w") as f:
        f.write(srt.compose(distext))

    print(f"Finished displacing {disfilename}. Displaced file saved as {disfilepath}.")

print("All files have been processed. Exiting the programme.")
