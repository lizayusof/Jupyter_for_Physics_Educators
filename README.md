# Jupyter for Physics Educators

This repository contains notes and Jupyter Notebook examples for pre-university Physics educators who want to use Python to support teaching and learning. The materials are designed for beginners and use Cambridge International AS & A Level Physics (9702) topics as a content guide.

The workshop sequence moves from notebook basics to Physics models, simulations, data analysis, and classroom activity design. Participants can use the notebooks to explore how changing a parameter affects a calculation or graph, then adapt the activity for their own students.

## Learning goals

By working through the materials, educators will be able to:

- use Jupyter notebooks in Google Colab or a local Python environment;
- translate Physics equations into simple computational models;
- create and interpret graphs with appropriate quantities and units;
- explore parameters, assumptions, and model limitations;
- use code to support experimental data analysis; and
- adapt a notebook into a classroom-ready learning activity.

## Sessions and materials

| Session | Topic | Materials |
|---|---|---|
| 1 | Jupyter Notebook Crash Course | [Crash course notes (PDF)](Session_1/Jupyter_Notebook_Crash_Course.pdf) · [Python plotting example (PDF)](Session_1/Python_Plotting_Student_Example.pdf) |
| 2 | From Equations to Models | [Session notes (PDF)](Session_2/Jupyter_for_Physics_Educators_Session_2_From_Equations_to_Models.pdf) |
| 3 | Mechanics in Motion | [Notebook](Session_3/Session_03_Mechanics_in_Motion.ipynb) · [Session notes (PDF)](Session_3/Session_3_Mechanics_in_Motion.pdf) |
| 4 | Oscillations and Waves | [Notebook](Session_4/Session_04_Oscillations_and_Waves.ipynb) · [Session notes (PDF)](Session_4/Session_4_Oscillations_and_Waves.pdf) |
| 5 | Electricity and Magnetism | [Notebook](Session_5/Session_05_Electricity_and_Magnetism.ipynb) · [Session notes (PDF)](Session_5/Session_5_Electricity_and_Magnetism.pdf) |
| 6 | Thermal and Modern Physics | [Notebook](Session_6/Session_06_Thermal_and_Modern_Physics.ipynb) · [Session notes (PDF)](Session_6/Session_6_Thermal_and_Modern_Physics.pdf) |
| 7 | Data Analysis and Experimental Skills | [Notebook](Session_7/Session_07_Data_Analysis_and_Experimental_Skills.ipynb) · [Session notes (PDF)](Session_7/Session_7_Data_Analysis_and_Experimental_Skills.pdf) |
| 8 | Classroom Design Studio | [Notebook](Session_8/Session_08_Classroom_Design_Studio.ipynb) · [Session notes (PDF)](Session_8/Session_8_Classroom_Design_Studio.pdf) |

## Running the notebooks

### Google Colab

Open [Google Colab](https://colab.research.google.com/), choose **File > Open notebook > GitHub**, and search for `lizayusof/Jupyter_for_Physics_Educators`. Select a notebook from Sessions 3–8. The notebook runs in your browser; save your own copy before making changes. Run the cells from top to bottom.

### Local Python or VS Code

Install Python 3, then install the packages used in the notebooks:

```bash
python -m pip install numpy matplotlib pandas
```

On some Windows systems, use `py -m pip install numpy matplotlib pandas` if the `python` command is unavailable. In VS Code, install the Python and Jupyter extensions, open the notebook, and select a Python kernel.

## How to use the notebooks

1. Read the learning goal and the Physics assumptions before running code.
2. Make a prediction before changing a parameter.
3. Run the notebook cells from top to bottom.
4. Change one parameter at a time and compare the result with your prediction.
5. Interpret the graph using the relevant Physics equation and units.
6. Discuss assumptions, uncertainty, and limitations where relevant.

The Session 7 spring data are simulated practice data, not experimental measurements. Replace them with actual readings when using the activity with laboratory data.

## Syllabus alignment

The examples draw on selected content and practical skills from the Cambridge International AS & A Level Physics 9702 syllabus for examination in 2025, 2026, and 2027. They are intended to support teaching and modelling activities and do not replace the full syllabus or official assessment materials.
