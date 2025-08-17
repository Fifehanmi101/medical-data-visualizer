import medical_data_visualizer as mdv
import matplotlib.pyplot as plt

if __name__ == "__main__":
    df = mdv.process_data()
    
    # Draw categorical plot
    fig1 = mdv.draw_cat_plot(df)
    fig1.savefig("catplot.png")
    
    # Draw heatmap
    fig2 = mdv.draw_heat_map(df)
    fig2.savefig("heatmap.png")
    
    plt.show()
