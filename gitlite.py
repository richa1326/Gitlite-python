import os #Interact with operating system
import sys #Used to read command line arguments 
import hashlib #Used to create hashes(fingerprints of files)
import shutil #Used for file copying and moving
from datetime import datetime #used to record commit time


GIT_DIR = ".gitlite"
OBJECTS_DIR = os.path.join(GIT_DIR, "objects")
COMMITS_DIR = os.path.join(GIT_DIR, "commits")
INDEX_FILE = os.path.join(GIT_DIR, "index")


def init():
    if os.path.exists(GIT_DIR):
        print("Repository already initialized.")
        return

    os.makedirs(OBJECTS_DIR)
    os.makedirs(COMMITS_DIR)

    with open(INDEX_FILE, "w") as f:
        pass

    print("Initialized empty GitLite repository.")


def hash_file(filepath):
    with open(filepath ,"rb") as f:
        content = f.read()

    sha= hashlib.sha1(content).hexdigest()
    object_path =os.path.join(OBJECTS_DIR , sha) #Creating path for storing object 


    if not os.path.exists(object_path):  #Check if object exists
        with open(object_path , "wb") as obj:
            obj.write(content)  # Stores file content inside object folder

    return sha #return file hash


def add(filename):

    if not os.path.exists(filename):  #Check if file exists
        print("File not found.")
        return
       
    file_hash = hash_file(filename)  #Generate hash of file

    with open(INDEX_FILE , "a") as index:
        index.write(f"{filename}:{file_hash}\n")         

    print(f"Added {filename}")


def commit(message):
   
    if not os.path.exists(INDEX_FILE):
        print("Nothing to commit.")
        return

    with open(INDEX_FILE , "r") as index:  #Read staged files
       files = index.readlines() #get all staged files
       
    if not files:
        print("Nothing staged.")
        return

    commit_data = f"Message:{message}\n"
    commit_data+= f"Time:{datetime.now()}\n"

    commit_data += "\nFiles:\n"
    commit_data += "".join(files)

    commit_hash = hashlib.sha1(commit_data.encode()).hexdigest()  #create unique commit id
    commit_path = os.path.join(COMMITS_DIR, commit_hash) #create commit file path

    with open(commit_path, "w") as commit_file:
        commit_file.write(commit_data)

    open(INDEX_FILE, "w").close() #clear staging area

    print(f"Committed with id {commit_hash}")


def log(): #Shows commit history 

    commits=os.listdir(COMMITS_DIR) #Gets list of commits.
    

    if not commits:
        print("No commits yet.")
        return
    
    for commit in commits[::-1]: #commit in  reverse order(latest one first)
             print("\nCommit:", commit)

    with open(os.path.join(COMMITS_DIR, commit)) as f:
           print(f.read())    
             
def main():
    if len(sys.argv) < 2:
        print("Usage: python gitlite.py <command>")
        return

    command = sys.argv[1] #Reads command from terminal 

    if command == "init": #runs init 
        init()

    elif command == "add":  #reads add with filename
        add(sys.argv[2])

    elif command == "commit":  #reads commit message 
        message = sys.argv[2]
        commit(message)

    elif command == "log":  #shows commit history 
        log()

    else:
        print("Unknown command")


if __name__ == "__main__": #Runs program when executed directly 
    main()
