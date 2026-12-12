# OutbreakLab: Interactive Disease Transmission Simulator

**CISC-121 | Queen's University**

## 🎬 Demo Video

https://github.com/user-attachments/assets/4f881508-7394-489a-a97c-c3a8b9aed8aa

## Project Description

OutbreakLab is an interactive Python application that demonstrates how infectious diseases spread throughout a population. The application combines computer science and epidemiology to help users understand how factors such as vaccination, vaccine effectiveness, transmission probability, mortality, population density, and contact frequency influence disease outbreaks.

Users can customize or randomize experiment settings and observe an outbreak unfold automatically through an interactive graphical interface. Individuals are randomly distributed throughout a virtual environment, with some forming clusters and others remaining more isolated. Each individual is represented by a colour-coded marker that changes according to their infection status.

The application incorporates recursive merge sort, binary search, and recursive depth-first search to demonstrate how algorithms covered in this course can be applied to a real-world problem.

OutbreakLab is intended as an educational tool rather than a clinical or epidemiological prediction model.

## Screenshots

*Figure 1: Main simulation interface and experiment settings.*

![Main simulation interface](image-1.png)
---
![Experiment settings](image-2.png)

*Figure 2: Disease transmission and population changes during an outbreak.*

![Outbreak in progress](image-3.png)

*Figure 3: Recursive infection tracing.*

![Recursive infection tracing](image-4.png)

## Features

### Interactive Simulation

- Generate a randomly distributed population of 50–500 individuals.
- Observe disease transmission automatically over time.
- Play, pause, reset, and manually advance or rewind the simulation.
- Adjust playback speed to 0.5×, 1×, 2×, or 4×.
- Generate a new randomized population for each experiment.
- Randomize experiment parameters within predefined ranges.
- Monitor simulation progress using a progress bar.

### Customizable Experiment Settings

| Parameter | Available Range | Default Value |
|---|---|---|
| Population size | 50–500 | 200 |
| Initially infectious individuals | 1–20 | 5 |
| Vaccination rate | 0–100% | 30% |
| Vaccine effectiveness | 0–100% | 90% |
| Transmission probability | 0–100% | 20% |
| Mortality probability | 0–100% | 5% |
| Infectious period | 1–14 days | 7 days |
| Maximum daily contacts | 1–15 | 5 |
| Contact radius | 3–40 | 15 |
| Simulation duration | 10–100 days | 50 days |

### Randomized Experiment Settings

The Randomize Settings button generates experiment parameters within predefined ranges to encourage users to explore different outbreak scenarios without frequently generating extreme parameter combinations.

Users can review or modify these randomized settings before starting the simulation.

### Population Visualization

Each individual is represented by a colour-coded marker:

| Colour | Population State | Description |
|---|---|---|
| Blue | Susceptible | Can become infected at the full transmission probability |
| Red | Infectious | Can transmit the disease |
| Green | Recovered | Has recovered and gained immunity |
| Purple | Vaccinated | Has a reduced probability of infection depending on vaccine effectiveness |
| Grey (X) | Deceased | Has died from the disease |

Infectious individuals can transmit the disease to susceptible or vaccinated individuals within their contact radius. At the end of the infectious period, infected individuals either recover or die according to the selected mortality probability.

Users can hover over individual markers to view their identification number, current infection status, original vaccination status, and number of nearby individuals.

### Vaccination and Vaccine Effectiveness

Vaccination rate determines the percentage of initially susceptible individuals who receive the vaccine.

Vaccine effectiveness determines how much vaccination reduces the probability of infection.

The infection probability for a vaccinated individual is calculated using:

`Infection probability = Transmission probability × (1 − Vaccine effectiveness)`

For example, if transmission probability is 60% and vaccine effectiveness is 90%, a vaccinated individual has a 6% probability of becoming infected per infectious contact.

Vaccinated individuals can experience breakthrough infections when vaccine effectiveness is below 100%. Once infected, vaccinated individuals can transmit the disease, recover, or die according to the same rules as other infected individuals.

### Outbreak Statistics

The application displays live counts for each population state:

- Susceptible individuals.
- Infectious individuals.
- Recovered individuals.
- Vaccinated individuals who have not become infected.
- Deceased individuals.

The application also calculates three additional statistics:

- **Ever Infected:** Total number of individuals who have been infected since the beginning of the simulation, including infectious, recovered, and deceased individuals.
- **Attack Rate:** Percentage of the total population that has been infected.
- **Breakthrough Infections:** Number of initially vaccinated individuals who have become infected.

### Algorithm Visualization

- Select an initially infectious individual.
- Highlight the selected individual.
- Visualize the selected individual's contact radius.
- Recursively trace downstream infections.
- Display transmission links between individuals.
- Explore explanations of the algorithms and disease model through the Algorithm Lab.

## Algorithms and Programming Concepts

### 1. Recursive Merge Sort

Merge sort is used to organize individuals according to their horizontal coordinates.

The algorithm recursively divides the population into smaller lists until the base case is reached. The sorted sublists are then merged to produce an ordered population.

Sorting the population allows binary search to identify potential nearby contacts more efficiently.

**Time Complexity:** O(n log n)

**Auxiliary Space Complexity:** O(n)

### 2. Binary Search

Binary search identifies the beginning of the coordinate range surrounding an individual.

Rather than immediately checking every individual in the population, the algorithm searches the sorted coordinates to identify potential nearby contacts. The Euclidean distance between individuals is then calculated to determine whether they are within the contact radius.

**Binary Search Time Complexity:** O(log n)

The overall neighbor search may still have a worst-case time complexity of O(n²) when many individuals are located within the same search range.

### 3. Recursive Depth-First Search (DFS)

Recursive depth-first search is used to trace the spread of infection from an initially infectious individual.

The algorithm explores individuals infected by the selected person before recursively exploring subsequent infections. A visited set prevents individuals from being explored more than once.

This approach applies concepts from recursive maze traversal covered in CISC-121, including base cases, recursive calls, visited sets, and exploration of different branches.

**Time Complexity:** O(V + E), where V represents visited individuals and E represents examined transmission links.

### Additional Programming Concepts

| Programming Concept | Application |
|---|---|
| Functions | Separate simulation logic, algorithms, and GUI components |
| Recursion | Merge sort and depth-first search |
| Searching | Binary search for nearby individuals |
| Sorting | Ordering individuals by spatial coordinates |
| Conditional Statements | Determine infection, recovery, vaccination, and mortality outcomes |
| Loops | Simulate daily transmission and generate interface controls |
| Nested Loops | Explore interactions between individuals |
| Lists | Store population states, coordinates, and simulation history |
| Dictionaries | Store experiment parameter specifications, new infections, and population statistics |
| Sets | Track visited individuals and initially vaccinated individuals |
| Tuples | Store individual coordinates and experiment parameter specifications |
| Comprehensions | Construct lists, dictionaries, and sets |
| Randomization | Generate populations, experiment settings, and disease outcomes |
| Session State | Maintain simulation progress and playback settings |
| Caching | Avoid unnecessary recalculation during playback |

## Technologies Used

- **Python:** Core programming language.
- **Streamlit:** Interactive graphical user interface.
- **Plotly:** Interactive population visualization.
- **Random:** Randomized population generation, experiment settings, and disease transmission.
- **Math:** Distance calculations.
- **Time:** Automatic simulation playback.

## Repository Structure

```text
OutbreakLab/
├── app.py
├── model.py
├── requirements.txt
├── README.md
├── image-1.png
├── image-2.png
├── image-3.png
└── image-4.png
```

| File | Purpose |
|---|---|
| `app.py` | Graphical interface, playback controls, visualizations, and statistics |
| `model.py` | Disease simulation, population generation, and algorithms |
| `requirements.txt` | Required external Python libraries |
| `README.md` | Project documentation and reflections |
| `image-1.png` to `image-4.png` | Screenshots demonstrating the application's features |

## Installation and Running the Application

### Prerequisites

- Python 3.10 or newer.
- Git (if cloning the repository).
- A terminal or command prompt.
- A web browser.

### Step 1: Clone the Repository

```bash
git clone https://github.com/JayinH/OutbreakLab.git
cd OutbreakLab
```

Alternatively, download the repository as a ZIP file, extract its contents, and open the folder in Visual Studio Code or another Python development environment.

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment.

**macOS/Linux:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

On Windows, use `python` instead of `python3` if necessary.

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The application requires the following external libraries:

- Streamlit
- Plotly

### Step 4: Run the Application

```bash
python -m streamlit run app.py
```

The application should automatically open in your web browser. If it does not, navigate to:

http://localhost:8501

### Step 5: Use the Application

1. Adjust the experiment settings manually or click **Randomize Settings**.
2. Click **Apply Settings & Play** to generate a population and begin the simulation.
3. Adjust the playback speed as desired.
4. Observe how individuals change between susceptible, infectious, recovered, vaccinated, and deceased states.
5. Experiment with different vaccination rates and vaccine effectiveness values.
6. Use the playback controls to pause, resume, reset, or manually explore individual days.
7. Enable infection tracing to explore transmission chains.
8. Enable contact radius visualization to examine the spatial range of potential disease transmission.
9. Examine the outbreak statistics, including breakthrough infections.
10. Open the Algorithm Lab to learn how the underlying algorithms and disease model work.

## Lessons Learned

Developing OutbreakLab helped me understand how programming concepts and algorithms can be applied beyond assignment requirements. Rather than implementing sorting, searching, and recursion as isolated problems, I incorporated them into an interactive disease transmission simulation.

One important concept I explored was the relationship between sorting and searching. By using merge sort to organize individuals according to their coordinates, binary search could identify potential nearby contacts without immediately examining the entire population. This showed me how different algorithms can work together to solve a larger problem.

I also applied recursive depth-first search to trace infection chains. This helped me recognize the similarities between exploring a maze and following disease transmission through a network of individuals. The same core algorithms can be applied in many different contexts.

Developing the graphical interface introduced me to session state and caching. These concepts allow the application to preserve simulation progress and avoid regenerating the population whenever a user interacts with a playback control.

Throughout development, I also recognized that adding more features does not necessarily improve an application. Removing unnecessary statistics and user options helped simplify the interface while preserving the application's main educational purpose.

I also learned the importance of avoiding duplicate code. Initially, experiment parameters were defined separately for default values, randomization, and slider generation. By consolidating these specifications into a single dictionary and using loops to generate the sliders, I made the application easier to maintain and modify.

## Opportunities

In the future, I would like to extend the application by:

- Allowing individuals to move throughout the simulated environment.
- Incorporating waning immunity over time.
- Incorporating disease mutations.
- Allowing vaccination to reduce disease severity, mortality, and infectiousness.
- Introducing interventions such as quarantine, masking, and social distancing during an outbreak.
- Introducing different age groups with varying susceptibility and mortality probabilities.

### Current Model Limitations

OutbreakLab uses a simplified disease transmission model. Individuals remain at fixed locations, and recovery provides complete immunity.

Vaccination reduces susceptibility to infection according to the selected vaccine effectiveness but does not directly reduce mortality or infectiousness after infection.

Mortality is determined at the end of an individual's infectious period. All infectious individuals share the same infectious period and mortality probability.

The model does not account for incubation periods, individual differences in susceptibility, population movement, waning immunity, or reinfection.

The randomized experiment parameters are intended to generate varied educational scenarios rather than represent specific diseases.

Consequently, the simulation results should be interpreted as educational demonstrations rather than predictions of actual disease outbreaks.

## Wins

I am particularly proud of combining my interests in health sciences and computer science to create an interactive educational application. I am passionate about both fields, and this project reflects my interdisciplinary academic interests.

I am also proud of the interactive population visualization, which allows users to observe how an outbreak develops over time and how population density, vaccination rates, vaccine effectiveness, and mortality influence disease transmission.

Creating automatic playback controls, adjustable simulation speeds, randomized experiment settings, and visual infection tracing helped me better understand how underlying algorithms can be connected to a graphical interface.

This project strengthened my understanding of algorithm design, recursion, data structures, graphical interfaces, and the importance of writing maintainable code.

## About the Developer

**Jayin Hindocha**

CISC-121 | Queen's University

## Acknowledgements

- CISC-121 course materials on recursion, sorting, searching, and algorithm design.
- [Python Documentation](https://docs.python.org/3/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Plotly Documentation](https://plotly.com/python/)
- OpenAI ChatGPT for assistance with project planning, code development, code simplification, and documentation.
