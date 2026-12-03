import numpy as np
import matplotlib.pyplot as plt

def main():
    print("Hello from final-estadistica!")
    x = np.array([1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
    y = np.array([7.9, 8.5, 9.5, 8.6, 9.3, 10.0])

    plot_dispersion_diagram(x, y);


def plot_dispersion_diagram(x: np.array, y: np.array):

    b, a = np.polyfit(x, y, 1)  # y = a + b*x
    x_line = np.linspace(x.min(), x.max(), 100)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(x, y, label="Datos")
    ax.plot(x_line, a + b * x_line, color="C1", label=f"y = {a:.2f} + {b:.2f}x")

    ax.set_title("Título de la gráfica")
    ax.set_xlabel("Variable X")
    ax.set_ylabel("Variable Y")
    ax.legend()
    ax.grid(True, alpha=0.3)

    fig.tight_layout()
    plt.show()





if __name__ == "__main__":
    main()
