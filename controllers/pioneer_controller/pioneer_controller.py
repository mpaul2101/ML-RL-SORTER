from controller import Robot, Keyboard
import os

# --- SETUP FOLDERE AUTOMAT ---
# Aflam unde este fisierul scriptului curent
director_curent = os.path.dirname(os.path.abspath(__file__))
director_dataset = os.path.join(director_curent, "dataset")

# Cream folderele automat daca nu exista
os.makedirs(os.path.join(director_dataset, "verde"), exist_ok=True)
os.makedirs(os.path.join(director_dataset, "albastru"), exist_ok=True)
os.makedirs(os.path.join(director_dataset, "obstacol"), exist_ok=True)
# -----------------------------

# 1. Initializare robot si timp
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# 2. Conectarea Motoarelor
left_motor = robot.getDevice('left wheel')
right_motor = robot.getDevice('right wheel')
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))
left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)

# 3. Conectarea Camerei si a Tastaturii
cam = robot.getDevice('camera')
cam.enable(timestep)

keyboard = Keyboard()
keyboard.enable(timestep)

# 4. Contoare
contor_verde = 0
contor_albastru = 0
contor_obstacol = 0

print("--- Modul FOTO Activat ---")
print("Folderele au fost create automat in folderul controllerului!")

# 5. Bucla principala
while robot.step(timestep) != -1:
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
    if key == ord('V') or key == ord('v'):
        contor_verde += 1
        cale = os.path.join(director_dataset, "verde", f"img_{contor_verde}.jpg")
        if cam.saveImage(cale, 100) != -1:
            print(f"[OK] Poză VERDE salvată la: {cale}")
        else:
            print("[EROARE] Nu s-a putut salva!")
            
    elif key == ord('A') or key == ord('a'):
        contor_albastru += 1
        cale = os.path.join(director_dataset, "albastru", f"img_{contor_albastru}.jpg")
        if cam.saveImage(cale, 100) != -1:
            print(f"[OK] Poză ALBASTRĂ salvată la: {cale}")
        else:
            print("[EROARE] Nu s-a putut salva!")
            
    elif key == ord('O') or key == ord('o'):
        contor_obstacol += 1
        cale = os.path.join(director_dataset, "obstacol", f"img_{contor_obstacol}.jpg")
        if cam.saveImage(cale, 100) != -1:
            print(f"[OK] Poză OBSTACOL salvată la: {cale}")
        else:
            print("[EROARE] Nu s-a putut salva!")