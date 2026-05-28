from controller import Robot
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import os

# ==========================================
# 1. ARHITECTURA REȚELEI (Identică cu train.py)
# ==========================================
class ReteaRobot(nn.Module):
    def __init__(self):
        super(ReteaRobot, self).__init__()
        self.ochi = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        self.creier = nn.Sequential(
            nn.Linear(32 * 16 * 16, 128),
            nn.ReLU(),
            nn.Linear(128, 3)
        )

    def forward(self, x):
        x = self.ochi(x)
        x = x.view(x.size(0), -1)
        x = self.creier(x)
        return x

# ==========================================
# 2. CONFIGURĂRI ȘI ÎNCĂRCAREA CREIERULUI
# ==========================================
model = ReteaRobot()

# Găsim automat fișierul creier_robot.pth în folderul ml_model
cale_curenta = os.path.dirname(os.path.abspath(__file__))
cale_creier = os.path.join(cale_curenta, "..", "..", "ml_model", "creier_robot.pth")

print("Încărcăm creierul optimizat din:", cale_creier)
model.load_state_dict(torch.load(cale_creier))
model.eval() # Activăm modul de testare

# Clasele în ordine alfabetică (așa cum le citește PyTorch din foldere)
clase = ["Albastru", "Obstacol", "Verde"]

# ==========================================
# 3. INIȚIALIZARE WEBOTS
# ==========================================
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Configurare Cameră
cam = robot.getDevice('camera')
cam.enable(timestep)

# Configurare Motoare (Viteză constantă înainte pentru test)
left_motor = robot.getDevice('left wheel')
right_motor = robot.getDevice('right wheel')
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))
left_motor.setVelocity(1.5)
right_motor.setVelocity(1.5)

# Transformările pentru imagine (la fel ca la antrenament)
transformari = transforms.Compose([
    transforms.Resize((64, 64)),
    transforms.ToTensor()
])

print("--- Robotul a deschis ochii! AI-ul procesează imaginea corectă... ---")

# ==========================================
# 4. BUCLA PRINCIPALĂ (VEDERE LIVE CORECTATĂ)
# ==========================================
timer = 0.0

while robot.step(timestep) != -1:
    imagine_raw = cam.getImage()
    
    # Procesăm imaginea o dată la 0.5 secunde pentru a nu bloca consola
    if imagine_raw and timer > 0.5: 
        # SOLUȚIA PENTRU BUG-UL DE CULOARE:
        # Webots trimite BGRA. Îl citim brut, separăm canalele și le unim în RGB standard.
        imagine_bgra = Image.frombytes("RGBA", (cam.getWidth(), cam.getHeight()), imagine_raw)
        b, g, r, a = imagine_bgra.split()
        imagine_pil = Image.merge("RGB", (r, g, b))
        
        # Transformăm imaginea în Tensor-ul acceptat de PyTorch
        tensor_imagine = transformari(imagine_pil).unsqueeze(0)
        
        # Trimitem imaginea prin rețea fără să calculăm gradienți
        with torch.no_grad():
            predictie = model(tensor_imagine)
            # Softmax transformă scorurile brute în probabilități (0 la 1)
            probabilitati = torch.nn.functional.softmax(predictie[0], dim=0)
            scor_maxim, index_castigator = torch.max(probabilitati, dim=0)
            
        procentaj = scor_maxim.item() * 100
        rezultat = clase[index_castigator]
        
        # Extragem procente individuale pentru depanare live
        p_albastru = probabilitati[0].item() * 100
        p_obstacol = probabilitati[1].item() * 100
        p_verde = probabilitati[2].item() * 100
        
        # Logica de decizie
        if procentaj < 60.0:
            print(f"[?] CONFUZ | A:{p_albastru:.1f}% | V:{p_verde:.1f}% | O:{p_obstacol:.1f}% -> Presupun Obstacol")
        else:
            if rezultat == "Obstacol":
                 print(f"[_] LIBER / OBSTACOL ({procentaj:.1f}%)")
            elif rezultat == "Verde":
                 print(f"[!] ȚINTĂ GĂSITĂ: Cutie VERDE ({procentaj:.1f}%) | A:{p_albastru:.1f}% | O:{p_obstacol:.1f}%")
            elif rezultat == "Albastru":
                 print(f"[!] ȚINTĂ GĂSITĂ: Cutie ALBASTRĂ ({procentaj:.1f}%) | V:{p_verde:.1f}% | O:{p_obstacol:.1f}%")
                 
        timer = 0.0 # Resetăm temporizatorul
        
    timer += (timestep / 1000.0)