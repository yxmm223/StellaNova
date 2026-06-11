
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

gSensor_FL_Pin=16
gSensor_FR_Pin=18
gSensor_RL_Pin=22
gSensor_RR_Pin=24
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
    sp=0.02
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
        t1=Thread( target=ctrl_speed,args=(Motor_P_Pin,0.2))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_P_Pin,0.2)
        # GPIO.output(Motor_P_Pin,GPIO.HIGH)        
        GPIO.output(Motor_N_Pin,GPIO.LOW)
    else:
        GPIO.output(Motor_P_Pin,GPIO.LOW)
        # GPIO.output(Motor_N_Pin,GPIO.HIGH)
        t1=Thread( target=ctrl_speed,args=(Motor_N_Pin,0.2))
        th.append(t1)
        t1.start()
        # ctrl_speed(Motor_N_Pin,0.2)




def breakdown():
    global th
    global stopbit
    stopbit=True

    
    time.sleep(0.2)
    GPIO.output(gMotor_M1_P_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M1_N_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M2_P_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M2_N_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M3_P_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M3_N_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M4_P_Pin,GPIO.HIGH)
    time.sleep(0.02)
    GPIO.output(gMotor_M4_N_Pin,GPIO.HIGH)
    time.sleep(0.02)
    
def Relase():
    global th
    global stopbit    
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
    
def move_foward():

    ctrl_motor(Motor_i=1,Rev=True)
    ctrl_motor(Motor_i=2,Rev=True)
    ctrl_motor(Motor_i=3,Rev=True)
    ctrl_motor(Motor_i=4,Rev=True)


def move_back():
    ctrl_motor(Motor_i=1,Rev=False)
    ctrl_motor(Motor_i=2,Rev=False)
    ctrl_motor(Motor_i=3,Rev=False)
    ctrl_motor(Motor_i=4,Rev=False)
    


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


# Relase()

move_foward()

time.sleep(2)

breakdown()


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


