import math
import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
# def create_plot(fig, x_vals, y_vals, x_name, y_name, graph_title):  # line chart plotter
#     ax = fig.add_subplot(111)
#     ax.clear()  # to clear the previous plots
#     ax.plot(x_vals, y_vals,
#             marker='o')  # plot the graph using x and y values (marker ='o') used to put dots on the graph at the plotted points
#     ax.set_title(graph_title)  # write the graph title
#     ax.set_xlabel(x_name)  # write x-axis name
#     ax.set_ylabel(y_name)  # write y-axis name
#     ax.grid(True)  # create grids in the graph background


def create_bar_chart(fig, x_vals, y_vals, x_name, y_name, graph_title):  # bar chart plotter
    ax = fig.add_subplot(111)
    ax.clear()
    ax.bar(x_vals, y_vals)  # plot the bar chart
    ax.set_title(graph_title)
    ax.set_xlabel(x_name)
    ax.set_ylabel(y_name)
    ax.grid(True, axis='y')  # grid only on y-axis


def plot_multi_line(fig, x_vals, y_values_list, x_name, y_name, graph_title):
    """
    ax              : matplotlib.axes.Axes object (for embedding in GUI)
    x_vals          : list or array of X axis values
    y_values_list   : list of lists (each inner list is one Y variable)
    x_name          : label for X axis
    y_name          : label for Y axis
    graph_title     : title of the graph
    """
    ax = fig.add_subplot(111)
    ax.clear()  # Clear previous plots

    for i, y in enumerate(y_values_list):  # loop to plot each line in the graph
        if len(y) != len(x_vals):
            raise ValueError(
                f"Y{i + 1} length must match X length")  # warn the user about an error and stop the program
        ax.plot(x_vals, y, marker='o')

    ax.set_xlabel(x_name)
    ax.set_ylabel(y_name)
    ax.set_title(graph_title)
    ax.grid(True)


def plot_area_chart(fig, x_values, y_values_list, x_name, y_name, graph_title):
    """
    ax              : matplotlib.axes.Axes object (for embedding in GUI)
    x_values        : list or array of X axis values
    y_values_list   : list of lists (each inner list is one Y variable)
    y_labels        : optional list of labels for each Y variable
    x_name          : label for X axis
    y_name          : label for Y axis
    graph_title     : title of the graph
    """
    ax = fig.add_subplot(111)
    ax.clear()  # Clear previous plots

    for i, y in enumerate(y_values_list):
        if len(y) != len(x_values):
            raise ValueError(f"Y{i + 1} length must match X length")

        ax.fill_between(x_values, y, alpha=0.4)  # fill area under the line
        ax.plot(x_values, y, marker='o')  # plot the outline line

    ax.set_xlabel(x_name)
    ax.set_ylabel(y_name)
    ax.set_title(graph_title)
    ax.grid(True)


def create_graphs(n, plot_functions, graphs_info, frame):
    # Clear previous graphs
    for widget in frame.winfo_children():
        widget.destroy()

    cols = math.ceil(math.sqrt(n))

    for i in range(n):
        row = i // cols
        col = i % cols

        # Frame to hold figure + toolbar
        graph_frame = tk.Frame(frame, bd=2, relief="groove")
        graph_frame.grid(row=row, column=col, padx=10, pady=10)

        # Create figure
        if n <= 4:
            fig = Figure(figsize=(9, 4), dpi=100)
        elif n > 4 and n <= 6:
            fig = Figure(figsize=(5.7, 4), dpi=100)

        # Call plotting function
        plot_func = plot_functions[i % len(plot_functions)]

        x_data = graphs_info[0][i] if i < len(graphs_info[0]) else graphs_info[0][0]
        y_data = graphs_info[1][i] if i < len(graphs_info[1]) else graphs_info[1][0]
        x_name = graphs_info[2][i]
        y_name = graphs_info[3][i]
        title = graphs_info[4][i]

        if plot_func == create_bar_chart:
            # For single-line plots, if y_data is a list of lists, take the first list
            y_data = y_data[0]

        plot_func(fig, x_data, y_data, x_name, y_name, title)

        # Embed figure in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

        # Add navigation toolbar
        toolbar = NavigationToolbar2Tk(canvas, graph_frame)
        toolbar.update()
