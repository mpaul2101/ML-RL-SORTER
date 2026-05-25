from controller import Robot, Keyboard
import os

# 1. Initializare robot si timp
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# 2. Conectarea Motoarelor
left_motor = robot.getDevice('left wheel')
right_motor = robot.getDevice('right wheel')
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))
left_motor.setVelocity(0.0) # Il pornim oprit
right_motor.setVelocity(0.0)

# 3. Conectarea Camerei si a Tastaturii
cam = robot.getDevice('camera')
cam.enable(timestep)

keyboard = Keyboard()
keyboard.enable(timestep)

# 4. Variabile pentru a numara pozele salvate
contor_verde = 0
contor_albastru = 0
contor_obstacol = 0

print("--- Modul FOTO Activat ---")
print("Foloseste Sagetile (Sus, Jos, Stanga, Dreapta) in lumea 3D pentru a conduce.")
print("Apasa 'V' cand vezi o cutie VERDE.")
print("Apasa 'A' cand vezi o cutie ALBASTRA.")
print("Apasa 'O' cand vezi un OBSTACOL sau nimic relevant.")

# 5. Bucla principala
while robot.step(timestep) != -1:
    
    # Citim tasta apasata
    key = keyboard.getKey()
    
    # --- LOGICA DE CONDUS ---
    v_stanga = 0.0
    v_dreapta = 0.0
    
    if key == Keyboard.UP:
        v_stanga = 3.0
        v_dreapta = 3.0
    elif key == Keyboard.DOWN:
        v_stanga = -3.0
        v_dreapta = -3.0
    elif key == Keyboard.LEFT:
        v_stanga = -2.0
        v_dreapta = 2.0
    elif key == Keyboard.RIGHT:
        v_stanga = 2.0
        v_dreapta = -2.0

    left_motor.setVelocity(v_stanga)
    right_motor.setVelocity(v_dreapta)
    
    # --- LOGICA DE FOTOGRAFIERE ---
    # In Webots, tasta 'V' are codul ASCII 86 (sau poti folosi 'v' mic - 118)
    # Folosim functia cam.saveImage(calea, calitatea)
    
    if key == ord('V') or key == ord('v'):
        contor_verde += 1
        cale = f"dataset/verde/img_{contor_verde}.jpg"
        cam.saveImage(cale, 100)
        print(f"Poză VERDE salvată! Total: {contor_verde}")
        
    elif key == ord('A') or key == ord('a'):
        contor_albastru += 1
        cale = f"dataset/albastru/img_{contor_albastru}.jpg"
        cam.saveImage(cale, 100)
        print(f"Poză ALBASTRĂ salvată! Total: {contor_albastru}")
        
    elif key == ord('O') or key == ord('o'):
        contor_obstacol += 1
        cale = f"dataset/obstacol/img_{contor_obstacol}.jpg"
        cam.saveImage(cale, 100)
        print(f"Poză OBSTACOL salvată! Total: {contor_obstacol}")