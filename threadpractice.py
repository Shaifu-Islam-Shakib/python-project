import threading
from time import sleep
from threading import Thread,current_thread,main_thread,get_native_id,active_count,Lock,RLock,enumerate,Semaphore,BoundedSemaphore,Event,Condition,Timer
# from threading import Thread,current_thread,main_thread,get_native_id,active_count,enumerate
#print(threading.current_thread().is_alive())
#print(threading.current_thread().name)
#print(threading.current_thread().ident)
""" step of creating thread
1. import Thread from threading
2. create function containing code to be executed parally
3. create new thread 
4. start new thread
"""


"""def display():
  for i in range(4):
    print(f" Hello World no {i}")
t1 = Thread(target= display)
t1.start()"""

def display(n,msg):
 # print('T1 threads details',current_thread())
  for i in range(n):
    #print(f"{msg}! {i}")
    pass
#t1 = Thread(target= display,args= (3,'Hello world'))
t1 = Thread(target= display,kwargs= {'n':5,'msg':'Hello world'})
#t1.start()
for i in range(5):
  pass
#print(current_thread())


""" Thread for Method """
class Example():
  @classmethod
  def display(self,n):
    for i in range(n):
      print('Hello World')
 # @staticmethod
  # def display(n):
#     for i in range(n):
#       print('Hello')
      
e1 = Example()
#t2 = Thread(target= e1.display,args = (4,))
## for classmethod and staticmethod
t2 = Thread(target= Example.display,args = (4,))
t2.start()
for i in range(4):
 # print('Parent Thread')
  pass
  
""" Create thread by class"""
videos = ['OOP Syllabus','Constructor','Destructor','File Handlanding']
for i in range(4):
 # sleep(1)
 # print('checking copyright')
 pass
class MyClass(Thread):
  def __init__(self,value):
    print('constructor calling')
    self.kid = value
    Thread.__init__(self)
  def run(self):
   if self.kid:
    for vid in videos:
      print(f"{vid} started uploading...")
      sleep(3)
      print(f"{vid} uploaded")
   else:
     for vid in videos:
      sleep(1)
      print(f"{vid} not suitable for kids")
   self.temp = 10+5
e1 = MyClass(False)
#e1.start()
#sleep(5)
#print('Temp result is',e1.temp)

""" configuring thread name """
def greet():
  print(current_thread().name)
  print('Good Morning! Mister')
def birthday():
  print('Happy birthday')
g1 = Thread(target= greet)
b1 = Thread(target = birthday)
# g1.start()
# b1.start()
print(g1.name)
#print(b1.name)

# set the name of the thread
g1.name = 'Greeting'
#print(g1.name)

""" build in function 
1. is_alive()
2.active_count()
3.main_thread()
4.enumerate()
5.get_native_id() """
# print(main_thread())
# print(active_count())
# print(enumerate())
# print(g1.is_alive())
# print(get_native_id())

""" join() 
 if one thread need to wait some time for other thread then we should go for join method 
 thread.join() = jotokkon na ei thread er kaj ses na hocce totokkhon onno thread er kaj shuro hbe na
 """
# def upload():
#   print('video uploading...')
#   sleep(3)
#   print('video uploaded')
# def notification():
#   print('Video uploaded successfully')
#   sleep(2)
# u1 = Thread(target= upload)
# n1 = Thread(target= notification)
# u1.start()
# u1.join()
# n1.start()
# n1.join()
# for i in range(3):
#   print('Hello')

""" Race condition
It's a bug generated when we doing multi-processing.It occurs because two or more threads tried to update the same variable and result into unreliable output 
we can mitigate race condition by using thread synchronization techniques

Thread synchronization os defined as a mechanism which ensure that two or more concurrent thread don not simultaneoulsy execute some particular program segment known as critical section

thread synchronization techniques are:
1.Locks
2.R-Lock
3.semaphores
    *** Locks ***
Threading module provide a lock class to deal with race condition
Lock has two state:
Locked: The lock has been acquired by one thread and any thread that make an attempt to acquire it must be wait until it is released
Unlocked: The lock has not been acquired and can be acquired by next thread that make an attempt
=> step of Lock:
1. create an lock class
2. acquire lock using acquire()
3. release lock using release()

=> acquire()
1. change the state of code to Locked
2. other thread have to wait until lock is released by current working thread
syntax : lock_object.acquire([blocking=True],timeout=-1)

=> release()

*** in lock and rlock ,at a time only one thread are allowed to execute


    *** Semaphores ***
Semaphores can be used to limit the access to shared resources with limited capacity
=> BoundedSemaphore = when we acquire one thread and release two thread,it can crash the system in future.so mitigate that situation ww should use BoundedSemaphore class
*** in semaphores at a time max 3 thread are allowed to execute
"""
myLock = Lock()
rlock = RLock()
#semaphores = Semaphore(3)
semaphores = BoundedSemaphore(3)
def show(name):
  semaphores.acquire()
  for i in range(2):
    print(name)
    sleep(3)
  semaphores.release()

s1 = Thread(target = show,args= ('Thread-1',))
s2 = Thread(target = show,args= ('Thread-2',))
s3 = Thread(target = show,args= ('Thread-3',))
s4 = Thread(target = show,args= ('Thread-4',))
s5 = Thread(target = show,args= ('Thread-5',))
s6 = Thread(target = show,args= ('Thread-6',))
# s1.start()
# s2.start()
# s3.start()
# s4.start()
# s5.start()
# s6.start()
"""
***Lock practical***
def lock_practice(mylock,msg):
  myLock.acquire(timeout=1)
  for i in range(3):
    print(msg)
  sleep(3)
  myLock.release()
l1= Thread(target = lock_practice,args= (myLock,'hello'))
l2= Thread(target = lock_practice,args= (myLock,'Hiii'))
l1.start()
l2.start()
"""
class Bus_ticket():
  def __init__(self,name,available_ticket,myLock):
    self.name = name
    self.available_ticket = available_ticket
    self.myLock = myLock
  def reseve_ticket(self,ticket_amount):
    self.myLock.acquire()
    print(f"we have only {self.available_ticket} tickets")
    if self.available_ticket >= ticket_amount:
      print(f"{ticket_amount} are allocated to {current_thread().name}")
      self.available_ticket -= ticket_amount
    else:
      print(f"Oppps! Sorry we have {self.available_ticket} tickets")
    self.myLock.release()

marsa = Bus_ticket('Marsa',2,myLock)
#u1 = Thread(target = marsa.reseve_ticket,args=(int(input('Enter your ticket amount: ')),),name='Haris')
#u2 = Thread(target = marsa.reseve_ticket,args=(int(input('Enter your ticket amount: ')),),name='Ispi')
#u1.start()
#u2.start()


""" Thread communication 
 ==> three ways of thread communication
 1.event object
 by using event object we can communicate between two threads
 => step of event object communication
 1. create event object
 2. create two thread which will communicate
 3. put second thread in waiting by using wait()
 4. use set method in first thread after code
 => methods of event object
 1. set():
   • set internal flag to true
   • if flag is true, waitng thread strated executing
 2. reset():
   • reset internal flag to False
   • other method will wait again
 3. is_set():
   • return true if and only if interbal flag is true
 4. wait([timeout]):
   keep waitng until other method provide signal
   
   
   **** Conditional Object ****
  communication with multiple threads
  method:
  1. notify()
  2. notify_all()
  3. wait(timeout)
   **** Queue Object ****
  method:
  1. put(item,block = true) = insert item into queue 
  2. get() = delete item from queue
  
  
  
  *** daemon thread ***
  A diemon thread is a thread which rubs continuously
  in the background and provide support to all non-daemon thread
  when all non-daemon thread gets terminated automatically daemon thread gets terminated
"""

e = Event()
def task1():
  print(' fun game started')
  sleep(5)
  e.set()
  print('testing')
def task2():
  e.wait(2)
  print(e.is_set())
  if e.is_set():
   print('Task two fun')
t1 = Thread(target= task1)
t2 = Thread(target= task2)
# t1.start()
# t2.start()

def traffic_signal():
  while True:
    print('Light is green')
    e.set()
    sleep(5)
    print('Light is red')
    e.clear()
    sleep(3)
    e.set()
def traffic_msg():
  e.wait()
  while e.is_set():
    print('You can go')
    sleep(0.5)
  e.wait()
  print('outside while loop') 

ts = Thread(target= traffic_signal)
tm = Thread(target= traffic_msg)
#ts.start()
#tm.start()

con = Condition()
def write_temp():
  con.acquire()
  con.wait(timeout=0)
  with open('report.txt','w') as file:
    days =['saturday','sunday','monday','tuesday','wednesday','thursday','friday']
    for day in days:
      temp = input( f' Enter the temparature for {day}: ')
      file.write(temp + '\n')
  con.notify_all()
  con.release()
def max_temp():
  con.acquire()
  with open('report.txt','r') as file:
    data = file.readlines()
    max = float(data[0].strip('\n'))
    for da in data[1:]:
       temp = float(da.strip('\n'))
       max = temp if temp > max else max
    print(f'Maximum temperature is {max}')
  con.release()
def avg_temp():
  con.acquire()
  with open('report.txt','r') as file:
    data = file.readlines()
    sum= 0 
    for d in data:
      temp = float(d.strip('\n'))
      sum += temp
    avg = sum / len(data)
    print(f'Avarage temparature is {avg}')
  con.release()
w1 = Thread(target= write_temp)
m1 = Thread(target= max_temp)
a1 = Thread(target= avg_temp)
#write_temp()
# max_temp()
# avg_temp()
# w1.start()
# m1.start()
# a1.start()

def daemons():
 for i in range(10):
   print(f'Training session - {i}')
   sleep(0.7)

d1 = Thread(target = daemons)
# d1.daemon = True 
# d1.start()
# print('Exam time started')
# print('Exam time over')

def delay(msg):
 for i in range(4):
  print(msg)
  sleep(1)

# ti1 = Timer(5,delay,('delay function',))
# ti1.start()
# print('Non delay function')