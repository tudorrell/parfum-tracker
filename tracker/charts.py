import matplotlib.pyplot as plt

from tracker.analysis import series_for


def plot_history(history, perfume, output_file):
    data = series_for(history, perfume)
    if len(data) == 0:
        return False

    for store, values in data.items():
        readings = values[0]
        prices = values[1]
        plt.plot(readings, prices, label=f"{perfume} - {store} (RON)")

    plt.legend()
    plt.savefig(output_file)
    plt.show()
    return True
