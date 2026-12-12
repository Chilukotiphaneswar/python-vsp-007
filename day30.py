'''

f = open('pp.txt')
print(f.read())
f.close()

#Best practice is we will use with statement
with open('pp.txt','r')as file:
    print(file)
    print(file.read())

#Writing to a file
#'w' mode will create a new file if not existing, else if already exist
#It will override the content

g = open('pp.txt','w')
print(g)
g.write("i love vizag")
g.close()


h = open("today.txt","w")
h.write("pfs-vsp-007 is good but sometime mischevious")
h.write("\n they make it as gang")
logs=['\nfirst id','\nvijay','\nkiriti']
#h.write(logs)#it needs only text
h.writelines(logs) #writelines(iterable)-->writes an iterable of strings  
#strings(such as list or tuple)
h.close()
print("Done")

subjects = ['python','\nsql','\n Aptitude']
with open("qwerty.txt","w") as file:
    file.writelines(subjects)
    #print(file.read()) #10 error

#when we use with block,we need not use close()

#Appending to file--> if file is already existing no change u can add the
#content,if not new file will be created
with open('today.txt','a')as file:
    file.write("\n Students need to finish last week ai mock interview")
    file.writelines(["\n vijay","\n kiriti","\n vinay",
                     "\n always chatting"])
    #print(file.read())

#Usecase: logging System
def log_activity(activity):
    """use logs to be stored"""
    with open ('log.txt','a') as log_file:
        log_file.write(activity+'\n')
        log_file.read()#it will get into except block
    except Exception as e:
        print("Error is",e)
    finally:
        print("file handling is important")
log_activity("phaneswar logged in for ai mock interview...")
log_activity("phaneswar is testing his microphone and camera")
log_activity("phaneswar started his ai mock interview")
log_activity("phaneswar is writing the code")
log_activity("phaneswar has finished and report created")
'''
#r+--> read and write -->preserves the eisiting content(data),
#new writes overwrite the characters from the start of the cursor...
'''
with open('phaneswar.txt','r+') as file:
    file.write("testing phase")
    print(file.read())

with open('log.txt','r+') as log_file:
    print(log_file.read())
    log_file.write("end of class")

'''
#now we will perform write first then read later

with open('log.txt','r+') as log_file:
    log_file.write("pfs-vsp-007")
    print(log_file.read())

#in above case we are performing write first content is overwritten
#from the start of the cursor and when u read it rmng content will
#be shown
#use case: Modifyng or updating parts of an extisiting file
    
