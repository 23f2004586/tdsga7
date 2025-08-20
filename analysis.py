# Marimo Interactive Analysis Notebook
# Data Scientist: 23f2004586@ds.study.iitm.ac.in

import marimo as mo
import pandas as pd
import altair as alt

# Cell 1: Initial setup and data creation
# This cell runs once to create the base DataFrame.
# Other cells that use 'raw_df' will depend on this one.
@mo.app.cell
def create_dataframe():
    mo.md("# Interactive Data Analysis")
    data = {
        'x_value': range(101),
        'y_value': [i * 1.5 + 5 * (i % 10) for i in range(101)]
    }
    raw_df = pd.DataFrame(data)
    return raw_df,

# Cell 2: Interactive Slider Widget
# This cell defines the slider. Its value is a reactive variable.
# Any cell that uses 'x_slider' will depend on its state.
@mo.app.cell
def create_slider():
    x_slider = mo.ui.slider(start=10, stop=100, step=5, value=50, label="Select max x-value:")
    return x_slider,

# Cell 3: Dynamic Markdown Output
# This cell's output changes based on the slider's value.
# It depends directly on 'x_slider' from Cell 2.
@mo.app.cell
def dynamic_markdown(x_slider):
    # The markdown content is dynamically generated from the slider's current value.
    dynamic_title = mo.md(f"""
        ### 📊 Analysis for x up to {x_slider.value}
        Use the slider to adjust the range of data being plotted.
        The chart below will update automatically.
    """)
    return dynamic_title,

# Cell 4: Data Filtering Logic
# This cell filters the original data based on the slider.
# It depends on 'raw_df' (from Cell 1) and 'x_slider' (from Cell 2).
@mo.app.cell
def filter_data(raw_df, x_slider):
    # The filtered_df is recalculated whenever x_slider.value changes.
    filtered_df = raw_df[raw_df['x_value'] <= x_slider.value]
    return filtered_df,

# Cell 5: Data Visualization
# This chart visualizes the *filtered* data.
# It depends on 'filtered_df' from Cell 4. When the filtered data
# changes, this cell re-runs to redraw the chart.
@mo.app.cell
def plot_data(filtered_df):
    chart = alt.Chart(filtered_df).mark_line(point=True).encode(
        x=alt.X('x_value', title='X Value'),
        y=alt.Y('y_value', title='Y Value'),
        tooltip=['x_value', 'y_value']
    ).properties(
        title='Relationship between X and Y'
    ).interactive()
    return chart,

# Cell 6: Display UI elements together
# This cell arranges the UI elements for a clean layout.
@mo.app.cell
def layout(x_slider, dynamic_title, chart):
    app_layout = mo.vstack([
        x_slider,
        dynamic_title,
        chart
    ])
    return app_layout,


if __name__ == "__main__":
    create_dataframe()
    create_slider()
    dynamic_markdown(create_slider[0])
    filter_data(create_dataframe[0], create_slider[0])
    plot_data(filter_data[1])
    layout(create_slider[0], dynamic_markdown[1], plot_data[1])

