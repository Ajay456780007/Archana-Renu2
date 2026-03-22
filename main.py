from Sub_Functions.Analysis import Analysis
from Sub_Functions.PLOT import PlotResults
from Sub_Functions.open_popup import open_popup

DB = ["DB1", "DB2"]

Choose = open_popup("Do you need Complete Execution:?")

if Choose == "Yes":

    for i in range(len(DB)):
        A = Analysis()

        A.Simulation_Analysis(DB[i])

        P = PlotResults()

        P.Graph_Results(DB[i])
else:

    for i in range(len(DB)):
        P = PlotResults()

        P.Graph_Results(DB[i])