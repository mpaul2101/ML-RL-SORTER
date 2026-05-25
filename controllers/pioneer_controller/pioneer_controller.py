from controller import Robot

# 1. Inițializăm robotul
robot = Robot()

# 2. Setăm ceasul intern (timestep)
timestep = int(robot.getBasicTimeStep())

# 3. Conectăm motoarele (Pioneer 3-DX are aceste nume specifice)
left_motor = robot.getDevice('left wheel')
right_motor = robot.getDevice('right wheel')

# 4. Deblocăm motoarele pentru a se roti continuu (modul viteză)
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))

# 5. Îi dăm viteza (2 radiani pe secundă)
left_motor.setVelocity(2.0)
right_motor.setVelocity(2.0)

# 6. Bucla principală a simulatorului
while robot.step(timestep) != -1:
        pass # Robotul va continua să meargă în față la infinit