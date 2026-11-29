<p align="center">
  <img src="assets/readme_banner.svg" alt="Jupyter for Physics Educators: Python notebooks for modelling, data analysis, and classroom learning" width="100%">
</p>

<h1 align="center">Jupyter for Physics Educators</h1>

<p align="center"><strong>A beginner-friendly workshop for bringing Python notebooks into pre-university Physics teaching.</strong></p>

This repository contains session notes and Jupyter Notebook examples for Physics educators. The activities use selected Cambridge International AS & A Level Physics (9702) content to explore equations, models, simulations, graphs, and experimental data.

## Workshop schedule

**30 November–2 December 2026 · Royale Chulan Seremban**

<p align="center">
  <img src="assets/workshop_schedule.png" alt="Workshop timetable for Jupyter for Physics Educators, 30 November to 2 December 2026 at Royale Chulan Seremban" width="100%">
</p>

## What you will learn

- Use Jupyter notebooks in Google Colab or a local Python environment.
- Translate Physics equations into computational models.
- Create and interpret graphs with appropriate quantities and units.
- Explore parameters, assumptions, and model limitations.
- Use code to support practical data analysis.
- Adapt a notebook into a classroom-ready learning activity.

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

## Run the notebooks

### Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Choose **File → Open notebook → GitHub**.
3. Search for `lizayusof/Jupyter_for_Physics_Educators` and select a notebook from Sessions 3–8.
4. Run cells from top to bottom. Save a copy before making changes.

### Local Python or VS Code

Install Python 3 and the packages used in the notebooks:

```bash
python -m pip install numpy matplotlib pandas
```

On some Windows systems, use `py -m pip install numpy matplotlib pandas` if `python` is unavailable. In VS Code, install the Python and Jupyter extensions, open a notebook, and select a Python kernel.

## Suggested learning routine

1. Read the learning goal and the Physics assumptions.
2. Make a prediction before changing a parameter.
3. Run the notebook cells from top to bottom.
4. Change one parameter at a time and compare the result with your prediction.
5. Interpret the graph using the relevant equation and units.
6. Discuss assumptions, uncertainty, and limitations.

The spring data in Session 7 are simulated practice data, not experimental measurements. Replace them with actual readings when using the activity with laboratory data.

## Syllabus alignment

The examples draw on selected content and practical skills from the Cambridge International AS & A Level Physics 9702 syllabus for examination in 2025, 2026, and 2027. They support classroom teaching and modelling activities; they do not replace the full syllabus or official assessment materials.
