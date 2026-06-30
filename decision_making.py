from plotting_functions import *
from sheet_functions import get_column


def build_plot_functions_from_input(graph_types_string):
    AVAILABLE_PLOTS = {
        "bar": create_bar_chart,
        "multi": plot_multi_line,
        "area": plot_area_chart
    }
    plot_functions = []

    choices = graph_types_string.lower().split(",")

    for choice in choices:
        choice = choice.strip()
        if choice in AVAILABLE_PLOTS:
            plot_functions.append(AVAILABLE_PLOTS[choice])
        else:
            print(f"⚠ Unknown plot type ignored: {choice}")

    return plot_functions


def graph_data(x_values, y_values, x_names, y_names, titles):
    graph_list = []
    graph_list.append(x_values.split(","))#['date','date']
    y_list = y_values.split() # "volume,temp gas,temp" ====> ["volume,temp","gas,temp"]
    y_list = [i.split(",") for i in y_list] #====>[['volume','temp'],['gas','temp']]
    graph_list.append(y_list)
    graph_list.append(x_names.split(","))
    graph_list.append(y_names.split(","))
    graph_list.append(titles.split(","))
    x = []
    for i in range(len(graph_list[0])):
        x.append(get_column(graph_list[0][i]))
    graph_list[0] = x
    all_y = []
    for y in range(len(y_list)):
        current_y = []
        for a in range(len(graph_list[1][y])):
            current_y.append(get_column(graph_list[1][y][a]))
        all_y.append(current_y)
        graph_list[1][y] = all_y[y]
    return graph_list
