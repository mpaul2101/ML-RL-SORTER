
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

# ==========================================
# 1. PREGATIREA DATELOR
# ==========================================
# Transformam pozele in Tensori si le redimensionam la 64x64 pixeli
transformari = transforms.Compose([
    transforms.Resize((64, 64)),
    transforms.ToTensor()
])

# PyTorch citeste automat folderele si pune etichetele: albastru(0), obstacol(1), verde(2)
dataset_complet = datasets.ImageFolder(root='dataset', transform=transformari)
incarcator_date = DataLoader(dataset_complet, batch_size=16, shuffle=True)

# ==========================================
# 2. ARHITECTURA REȚELEI (Perceptronul Multiclasa)
# ==========================================
class ReteaRobot(nn.Module):
    def __init__(self):
        super(ReteaRobot, self).__init__()
        
        # Straturi care "vad" formele (Convolutii)
        self.ochi = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2)
        )
        
        # Aici este Perceptronul Multiclasa din Cursul 10!
        self.creier = nn.Sequential(
            nn.Linear(32 * 16 * 16, 128),
            nn.ReLU(),
            nn.Linear(128, 3) # 3 pentru ca avem 3 clase (verde, albastru, obstacol)
        )

    def forward(self, x):
        x = self.ochi(x)
        x = x.view(x.size(0), -1) # Aplatizam matricea intr-un vector lung
        x = self.creier(x)
        return x

model = ReteaRobot()

# ==========================================
# 3. OPTIMIZAREA (Cursul 11)
# ==========================================
# Criteriul de eroare
functie_cost = nn.CrossEntropyLoss()

# Optimizatorul: aplica w_nou = w_vechi - alpha * gradient
# lr = learning rate (rata de invatare alpha)
optimizator = optim.Adam(model.parameters(), lr=0.001)

# ==========================================
# 4. BUCLA DE ANTRENAMENT (Epocile)
# ==========================================
epoci = 10 # De cate ori trecem prin tot setul de date

print("Incepem antrenamentul matematic...")

for epoca in range(epoci):
    eroare_totala = 0.0
    
    for imagini, etichete in incarcator_date:
        # Pasul A: Resetam gradientii (derivatele vechi)
        optimizator.zero_grad()
        
        # Pasul B: Forward (Ghicim ce e in poza)
        predictii = model(imagini)
        
        # Pasul C: Calculam cat am gresit
        eroare = functie_cost(predictii, etichete)
        
        # Pasul D: Backpropagation (Calculam gradientul - derivata)
        eroare.backward()
        
        # Pasul E: Aplicam formula de actualizare a ponderilor
        optimizator.step()
        
        eroare_totala += eroare.item()
        
    print(f"Epoca {epoca+1}/{epoci} -> Eroare (Loss): {eroare_totala/len(incarcator_date):.4f}")

# Salvam "creierul" la final
torch.save(model.state_dict(), "creier_robot.pth")
print("Antrenament complet! Modelul a fost salvat in 'creier_robot.pth'.")