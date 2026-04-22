import numpy as np
import matplotlib.pyplot as plt


class KalmanFilter2D:
    def __init__(self, dt):
        # Matrice d'état [x, y, vx, vy]
        self.F = np.array([[1, 0, dt, 0],
                           [0, 1, 0, dt],
                           [0, 0, 1, 0],
                           [0, 0, 0, 1]])

        self.H = np.array([[1, 0, 0, 0],
                           [0, 1, 0, 0]])

        self.Q = np.eye(4) * 0.05  # Bruit de processus
        self.R = np.eye(2) * 0.5  # Bruit de mesure

        self.x = np.zeros((4, 1))  # État initial
        self.P = np.eye(4) * 10  # Covariance initiale

    def predict(self):
        self.x = self.F @ self.x
        self.P = self.F @ self.P @ self.F.T + self.Q
        return self.x[:2].flatten()

    def update(self, z):
        z = np.array(z).reshape(2, 1)
        y = z - self.H @ self.x
        S = self.H @ self.P @ self.H.T + self.R
        K = self.P @ self.H.T @ np.linalg.inv(S)

        self.x = self.x + K @ y
        self.P = (np.eye(4) - K @ self.H) @ self.P
        return self.x[:2].flatten()


# Simulation
dt = 0.1
kf = KalmanFilter2D(dt)

# Générer une trajectoire bruitée
t = np.arange(0, 10, dt)
true_x = t
true_y = np.sin(t)
measurements = np.column_stack([true_x + np.random.randn(len(t)) * 0.3,
                                true_y + np.random.randn(len(t)) * 0.3])

# Filtrage
filtered = []
for z in measurements:
    kf.predict()
    filtered.append(kf.update(z))

filtered = np.array(filtered)

# Affichage
plt.figure(figsize=(10, 8))
plt.plot(true_x, true_y, 'g-', label='Trajectoire réelle', linewidth=2)
plt.plot(measurements[:, 0], measurements[:, 1], 'r.', label='Mesures bruitées', alpha=0.5)
plt.plot(filtered[:, 0], filtered[:, 1], 'b-', label='Filtre de Kalman', linewidth=2)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Filtrage de Kalman 2D')
plt.legend()
plt.grid(True, alpha=0.3)
plt.axis('equal')
plt.show()