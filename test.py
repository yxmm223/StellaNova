
import OPi.GPIO as GPIO
import orangepi.one
import time
from threading import Thread

gMotor_M4_P_Pin=5
gMotor_M4_N_Pin=3

gMotor_M3_P_Pin=11
gMotor_M3_N_Pin=13

gMotor_M2_P_Pin=21
gMotor_M2_N_Pin=19

gMotor_M1_P_Pin=8
gMotor_M1_N_Pin=10

gSensor_R_Pin=16
gSensor_M_Pin=18
gSensor_L_Pin=22
# gSensor_RR_Pin=24
th=[]


stopbit=False
# class MyThread(Thread):
#     def __init__(self, func, args):
#         '''
#         :param func: 可调用的对象
#         :param args: 可调用对象的参数
#         '''
#         Thread.__init__(self)
#         self.func = func
#         self.args = args
#         self.result = None

#     def run(self):
#         self.result = self.func(*self.args)
#     def stop(self):
        
#     def getResult(self):
#         return self.result



def ctrl_speed(pin_nu,sp):#sp= % speed ,must < 1
    # sp=0.02
    global stopbit

    while True:
        global stopbit
        spH=sp
        spL=1-sp
        GPIO.output(pin_nu,GPIO.HIGH)
        time.sleep(spH/100)
        GPIO.output(pin_nu,GPIO.LOW)
        time.sleep(spL/100)
        if stopbit==True:
            break
    


def ctrl_motor(Motor_i,Rev):
    global stopbit
    stopbit=False
    time.sleep(0.2)


    Motor_N_Pin=0
    global gMotor_M1_P_Pin
    global gMotor_M1_N_Pin
    global gMotor_M2_P_Pin
    global gMotor_M2_N_Pin
    global gMotor_M3_P_Pin
    global gMotor_M3_N_Pin
    global gMotor_M4_P_Pin
    global gMotor_M4_N_Pin
    global th
    
    if Motor_i==1:
        Motor_P_Pin=gMotor_M1_P_Pin
        Motor_N_Pin=gMotor_M1_N_Pin
    elif Motor_i==2:
        Motor_P_Pin=gMotor_M2_P_Pin
        Motor_N_Pin=gMotor_M2_N_Pin
    elif Motor_i==3:
        Motor_P_Pin=gMotor_M3_P_Pin
        Motor_N_Pin=gMotor_M3_N_Pin

    else:# M4
        Motor_P_Pin=gMotor_M4_P_Pin
        Motor_N_Pin=gMotor_M4_N_Pin


    if Rev is True:
        t1=Thread( target=ctrl_speed,args=(Motor_P_Pin,0.02))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_P_Pin,0.2)
        # GPIO.output(Motor_P_Pin,GPIO.HIGH)        
        GPIO.output(Motor_N_Pin,GPIO.LOW)
    else:
        GPIO.output(Motor_P_Pin,GPIO.LOW)
        # GPIO.output(Motor_N_Pin,GPIO.HIGH)
        t1=Thread( target=ctrl_speed,args=(Motor_N_Pin,0.02))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_N_Pin,0.2)


def LRctrl_motor(Rev):
    global stopbit
    stopbit=False
    time.sleep(0.2)


    Motor_N_Pin=0
    global gMotor_M1_P_Pin
    global gMotor_M1_N_Pin
    global gMotor_M2_P_Pin
    global gMotor_M2_N_Pin
    global gMotor_M3_P_Pin
    global gMotor_M3_N_Pin
    global gMotor_M4_P_Pin
    global gMotor_M4_N_Pin
    global th
    


    if Rev is True:#left
        t1=Thread( target=ctrl_speed,args=(gMotor_M1_P_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M4_P_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M2_N_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M3_N_Pin,0.2))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_P_Pin,0.2)
        # GPIO.output(Motor_P_Pin,GPIO.HIGH)        
        GPIO.output(gMotor_M1_N_Pin,GPIO.LOW)
        GPIO.output(gMotor_M4_N_Pin,GPIO.LOW)
        GPIO.output(gMotor_M2_P_Pin,GPIO.LOW)
        GPIO.output(gMotor_M3_P_Pin,GPIO.LOW)


        
    else:
        t1=Thread( target=ctrl_speed,args=(gMotor_M1_N_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M3_P_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M2_P_Pin,0.2))
        th.append(t1)
        t1.start()
        t1=Thread( target=ctrl_speed,args=(gMotor_M4_N_Pin,0.2))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_P_Pin,0.2)
        # GPIO.output(Motor_P_Pin,GPIO.HIGH)        
        GPIO.output(gMotor_M1_P_Pin,GPIO.LOW)
        GPIO.output(gMotor_M4_P_Pin,GPIO.LOW)
        GPIO.output(gMotor_M2_N_Pin,GPIO.LOW)
        GPIO.output(gMotor_M3_N_Pin,GPIO.LOW)
        # ctrl_speed(Motor_N_Pin,0.2)

def Breakdown():
    global th
    global stopbit
    stopbit=True

    GPIO.output(gMotor_M1_P_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M1_N_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M2_P_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M2_N_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M3_P_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M3_N_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M4_P_Pin,GPIO.HIGH)
    time.sleep(0.01)
    GPIO.output(gMotor_M4_N_Pin,GPIO.HIGH)
    time.sleep(0.01)
    
def Release():
    global th
    global stopbit    
    global broken
    stopbit=True
    
    time.sleep(0.02)
    GPIO.output(gMotor_M1_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M1_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M2_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M2_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M3_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M3_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M4_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    GPIO.output(gMotor_M4_P_Pin,GPIO.LOW)
    time.sleep(0.02)
    broken==False
def move_foward():   
    ctrl_motor(Motor_i=1,Rev=True)
    ctrl_motor(Motor_i=2,Rev=True)
    ctrl_motor(Motor_i=3,Rev=True)
    ctrl_motor(Motor_i=4,Rev=True)
    ctrl_motor(Motor_i=4,Rev=True)
    ctrl_motor(Motor_i=3,Rev=True)
    ctrl_motor(Motor_i=2,Rev=True)
    ctrl_motor(Motor_i=1,Rev=True)

    
    
    



def move_back():
    ctrl_motor(Motor_i=1,Rev=False)
    ctrl_motor(Motor_i=2,Rev=False)
    ctrl_motor(Motor_i=3,Rev=False)
    ctrl_motor(Motor_i=4,Rev=False)
    ctrl_motor(Motor_i=4,Rev=False)
    ctrl_motor(Motor_i=3,Rev=False)
    ctrl_motor(Motor_i=2,Rev=False)
    ctrl_motor(Motor_i=1,Rev=False)

    
   

def move_left():
    LRctrl_motor(True)

def move_right():
    LRctrl_motor(False)


####=======Main function=====
#Init:
BOARD = orangepi.one.BOARD
GPIO.setmode(GPIO.BOARD)
# print(BOARD)
#Init GPIO:
GPIO.setup(gMotor_M1_P_Pin,GPIO.OUT)
GPIO.setup(gMotor_M1_N_Pin,GPIO.OUT)
GPIO.setup(gMotor_M2_P_Pin,GPIO.OUT)
GPIO.setup(gMotor_M2_N_Pin,GPIO.OUT)
GPIO.setup(gMotor_M3_P_Pin,GPIO.OUT)
GPIO.setup(gMotor_M3_N_Pin,GPIO.OUT)
GPIO.setup(gMotor_M4_P_Pin,GPIO.OUT)
GPIO.setup(gMotor_M4_N_Pin,GPIO.OUT)

GPIO.setup(gSensor_L_Pin,GPIO.IN)
GPIO.setup(gSensor_M_Pin,GPIO.IN)
GPIO.setup(gSensor_R_Pin,GPIO.IN)


# runTime=0
while True:
    broken=False
    if GPIO.input(gSensor_M_Pin)==1:
        print("M")
        print("Detected gap!")
        # Breakdown()
        # time.sleep(0.1)
        # move_back()
        # time.sleep(3)
        # Release()
        # move_left()
        # time.sleep(0.5)
        # Release()
    if GPIO.input(gSensor_R_Pin)==0 and GPIO.input(gSensor_L_Pin)==0:
        broken=True
        print("LR")
        Breakdown()
        time.sleep(0.1)
        move_back()
        time.sleep(0.05)
        move_right()
        time.sleep(0.1)
        Release()
    if GPIO.input(gSensor_L_Pin)==0:
        broken=True
        print("L")
        Breakdown()
        time.sleep(0.1)
        move_right()
        time.sleep(0.3)
        Release()
        
    if GPIO.input(gSensor_R_Pin)==0:
        broken=True
        print("R")
        Breakdown()
        time.sleep(0.1)
        move_left()
        time.sleep(0.3)
        Release()
        # broken=True
    if broken==False:
        
        move_foward()
        
        time.sleep(0.05)
        Release()
        

# Relase()

# move_left()

# time.sleep(1)

# Relase()


# ctrl_motor(2,False)# you want to set the M1 run front

# time.sleep(2)

# Relase()

# ctrl_motor(3,False)# you want to set the M1 run front

# time.sleep(2)

# Relase()
# ctrl_motor(4,False)# you want to set the M1 run front

# time.sleep(2)

# Relase()
# ctrl_motor(Motor_i=2,Rev=False)# you want to set the M1 run front

# time.sleep(2)
# ctrl_motor(3,True)

# time.sleep(2)
# ctrl_motor(4,False)
# time.sleep(1)
#     break
#Loop
# while True:
#     ctrl_motor(Motor_i=1,Rev=True)# you want to set the M1 run front

#     time.sleep(2)
#     ctrl_motor(Motor_i=2,Rev=False)# you want to set the M1 run front

#     time.sleep(2)
#     ctrl_motor(3,False)

#     time.sleep(2)
#     ctrl_motor(4,False)
#     time.sleep(1)
#     break

# breakdown()


