import time
import random
import streamlit as st
import plotly.graph_objects as go

from model import simulate, trace_infections

# Configure the Streamlit application
st.set_page_config(page_title='OutbreakLab', page_icon='🦠', layout='wide')
st.title('🦠 OutbreakLab')
st.caption('An interactive disease transmission simulator')

# Define the colours and names of each population state
COLORS = {
    'S': '#5596db',
    'I': '#e45454',
    'R': '#36a276',
    'V': '#a185d5',
    'D': '#606060'
}

NAMES = {
    'S': 'Susceptible',
    'I': 'Infectious',
    'R': 'Recovered',
    'V': 'Vaccinated',
    'D': 'Deceased'
}

DOT_SIZE = 13

# Define experiment parameters: label, minimum, maximum, default, step, random minimum, random maximum
PARAMETERS = {
    'population': ('Population size', 50, 500, 200, 50, 100, 400),
    'initial': ('Initially infectious individuals', 1, 20, 5, 1, 2, 10),
    'vaccination': ('Vaccination rate (%)', 0, 100, 30, 1, 0, 70),
    'effectiveness': ('Vaccine effectiveness (%)', 0, 100, 90, 1, 50, 99),
    'transmission': ('Transmission probability (%)', 0, 100, 20, 1, 10, 60),
    'mortality': ('Mortality probability (%)', 0, 100, 5, 1, 0, 20),
    'recovery': ('Infectious period (days)', 1, 14, 7, 1, 3, 12),
    'contacts': ('Maximum daily contacts', 1, 15, 5, 1, 3, 12),
    'radius': ('Contact radius', 3, 40, 15, 1, 8, 25),
    'days': ('Simulation duration (days)', 10, 100, 50, 1, 30, 80)
}

# Define additional explanations for vaccination settings
HELP = {
    'vaccination': 'Percentage of individuals who are vaccinated, excluding initial infections.',
    'effectiveness': 'Percentage reduction in infection probability for vaccinated individuals.'
}

# Initialize experiment inputs using the default values
for key, parameter in PARAMETERS.items():
    if key + '_input' not in st.session_state:
        st.session_state[key + '_input'] = parameter[3]


# Convert experiment inputs into the settings required by the simulation
def get_settings(values):
    return (
        values['population'],
        values['initial'],
        values['vaccination'] / 100,
        values['transmission'] / 100,
        values['recovery'],
        values['contacts'],
        values['days'],
        values['mortality'] / 100,
        values['radius'],
        random.getrandbits(64),
        values['effectiveness'] / 100
    )


# Initialize session state to preserve simulation progress
if 'settings' not in st.session_state or len(st.session_state.settings) != 11:
    defaults = {key: parameter[3] for key, parameter in PARAMETERS.items()}

    st.session_state.update(
        settings=get_settings(defaults),
        day=0,
        playing=False,
        last_tick=time.monotonic()
    )


# Cache simulation results to prevent unnecessary recalculation
@st.cache_data
def run(settings):
    return simulate(*settings)


# Randomize all experiment parameters within reasonable ranges
def randomize_settings():
    for key, parameter in PARAMETERS.items():
        label, minimum, maximum, default, step, random_min, random_max = parameter

        st.session_state[key + '_input'] = random.randrange(
            random_min, random_max + 1, step
        )


# Create the experiment settings sidebar
with st.sidebar:
    st.header('Experiment Settings')
    st.button('🎲 Randomize Settings', on_click=randomize_settings, use_container_width=True)

    # Generate experiment sliders using the parameter dictionary
    with st.form('settings_form'):
        values = {}

        for key, parameter in PARAMETERS.items():
            label, minimum, maximum, default, step, random_min, random_max = parameter

            values[key] = st.slider(
                label, minimum, maximum, step=step,
                key=key + '_input', help=HELP.get(key)
            )

        start = st.form_submit_button('▶ Apply Settings & Play', use_container_width=True)

    st.caption('Customize or randomize your settings before beginning a new simulation.')

    st.divider()
    st.header('Playback Settings')

    speed = st.select_slider('Playback speed', options=[0.5, 1.0, 2.0, 4.0], value=1.0, format_func=lambda x: f'{x:g}×')
    trace = st.checkbox('Show recursive infection tracing', False)
    show_radius = st.checkbox('Show contact radius', False)


# Generate a new experiment when the user applies their settings
if start:
    st.session_state.update(
        settings=get_settings(values),
        day=0,
        playing=True,
        last_tick=time.monotonic()
    )

# Retrieve the active experiment settings
settings = st.session_state.settings

size, initial, vaccination, transmission, recovery, contacts, days, mortality, radius, experiment_id, effectiveness = settings


# Generate the simulation results
points, snapshots, history, children, neighbors = run(settings)


# Identify initially infectious and vaccinated individuals
roots = [i for i, state in enumerate(snapshots[0]) if state == 'I']
initially_vaccinated = {i for i, state in enumerate(snapshots[0]) if state == 'V'}


# Allow users to select an individual for infection tracing
if trace or show_radius:
    root = st.sidebar.selectbox(
        'Select initially infectious individual',
        roots,
        format_func=lambda x: f'Person {x + 1}',
        key=f'root_{experiment_id}'
    )
else:
    root = roots[0]


# Automatically refresh the dashboard according to playback speed
@st.fragment(run_every=1.0 / speed if st.session_state.playing else None)
def dashboard():
    state = st.session_state

    # Create the playback controls
    a, b, c, d, e = st.columns(5)

    if a.button('▶ Play', disabled=state.playing, use_container_width=True):
        if state.day == days:
            state.day = 0

        state.playing = True
        state.last_tick = time.monotonic()
        st.rerun()

    if b.button('Ⅱ Pause', disabled=not state.playing, use_container_width=True):
        state.playing = False
        st.rerun()

    if c.button('−1 Day', disabled=state.playing or state.day == 0, use_container_width=True):
        state.day -= 1

    if d.button('+1 Day', disabled=state.playing or state.day == days, use_container_width=True):
        state.day += 1

    if e.button('↺ Reset', use_container_width=True):
        state.day = 0
        state.playing = False
        st.rerun()

    # Automatically advance time during playback
    now = time.monotonic()

    if state.playing and now - state.last_tick >= 0.95 / speed:
        state.day = min(days, state.day + 1)
        state.last_tick = now

    day = state.day

    # Display the simulation status and progress
    status = 'Playing' if state.playing else 'Paused'
    st.write(f'**Day {day} / {days}** | {status} | {speed:g}× Speed')
    st.progress(day / days)

    # Display the current population statistics
    current = history[day]

    for col, key in zip(st.columns(5), 'SIRVD'):
        col.metric(NAMES[key], current[key])

    # Create the population visualization
    st.subheader('Population Simulation')
    fig = go.Figure()

    # Display transmission links using recursive depth-first search
    if trace:
        visited, edges = trace_infections(children, root, day)

        xs = []
        ys = []

        for i, j in edges:
            xs.extend([points[i][0], points[j][0], None])
            ys.extend([points[i][1], points[j][1], None])

        fig.add_scatter(
            x=xs, y=ys, mode='lines',
            line=dict(color='#f59e0b', width=2),
            name='Transmission Links', hoverinfo='skip'
        )

    # Display individuals according to their current population state
    for key in 'SIRVD':
        ids = [i for i, s in enumerate(snapshots[day]) if s == key]

        fig.add_scatter(
            x=[points[i][0] for i in ids],
            y=[points[i][1] for i in ids],
            mode='markers',
            name=NAMES[key],
            marker=dict(
                color=COLORS[key],
                size=DOT_SIZE,
                opacity=0.90,
                symbol='x' if key == 'D' else 'circle',
                line=dict(width=0.5, color='#ffffff')
            ),
            text=[
                f'Person {i + 1}<br>Status: {NAMES[key]}'
                f'<br>Initially vaccinated: {"Yes" if i in initially_vaccinated else "No"}'
                f'<br>Nearby individuals: {len(neighbors[i])}'
                for i in ids
            ],
            hoverinfo='text'
        )

    # Highlight the selected individual
    if trace or show_radius:
        x, y = points[root]

        fig.add_scatter(
            x=[x], y=[y], mode='markers',
            marker=dict(size=DOT_SIZE + 10, symbol='circle-open', color='#f59e0b', line=dict(width=3)),
            name='Selected Individual'
        )

        # Display the selected individual's contact radius
        if show_radius:
            fig.add_shape(
                type='circle',
                x0=x - radius, x1=x + radius,
                y0=y - radius, y1=y + radius,
                line=dict(color='#f59e0b', dash='dot')
            )

    # Configure the size and appearance of the population visualization
    fig.update_layout(
        height=800,
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(range=[0, 100], visible=False, fixedrange=True),
        yaxis=dict(range=[0, 100], visible=False, scaleanchor='x', scaleratio=1, fixedrange=True),
        legend=dict(orientation='h', x=0.5, xanchor='center', y=-0.02, font=dict(size=14)),
        uirevision='population'
    )

    st.plotly_chart(fig, use_container_width=True, key='population')

    # Display infections discovered through recursive tracing
    if trace:
        st.caption(
            f'Recursive DFS identified {len(visited) - 1} downstream infections '
            f'originating from Person {root + 1} by day {day}.'
        )

    # Calculate outbreak statistics
    st.subheader('Outbreak Statistics')

    total = current['I'] + current['R'] + current['D']
    breakthrough = sum(snapshots[day][i] in 'IRD' for i in initially_vaccinated)

    # Display outbreak statistics
    a, b, c = st.columns(3)

    a.metric('Ever Infected', total)
    b.metric('Attack Rate', f'{total / size:.1%}')
    c.metric('Breakthrough Infections', breakthrough)

    # Display infection probabilities based on vaccine effectiveness
    st.caption(
        f'Infection probability per contact: '
        f'{transmission:.1%} for unvaccinated individuals and '
        f'{transmission * (1 - effectiveness):.1%} for vaccinated individuals.'
    )

    # Notify the user when no infectious individuals remain
    if current['I'] == 0:
        st.success('No infectious individuals remain in the population.')

    # Stop playback when the final day is reached
    if day == days:
        st.success('Simulation complete. Press Play to replay or apply new experiment settings.')

        if state.playing:
            state.playing = False
            st.rerun()


# Display the interactive dashboard
dashboard()


# Explain the algorithms used throughout the application
with st.expander('Algorithm Lab: How Does OutbreakLab Work?'):
    st.markdown("""
    ### 1. Recursive Merge Sort

    Individuals are sorted according to their horizontal coordinates.
    The algorithm recursively divides the population into smaller lists
    before merging them in sorted order.

    **Time Complexity:** O(n log n)

    ### 2. Binary Search

    Binary search identifies the beginning of the coordinate range
    surrounding an individual. The program then checks the distances
    of potential contacts rather than immediately searching the
    entire population.

    **Binary Search Time Complexity:** O(log n)

    The overall neighbor search may still require O(n²) time
    in densely populated environments.

    ### 3. Recursive Depth-First Search

    Recursive depth-first search follows the transmission tree
    starting from an initially infectious individual.

    A visited set prevents the algorithm from exploring the same
    individual more than once.

    This is similar to recursive maze traversal, where visited
    locations are tracked while exploring different paths.

    **Time Complexity:** O(V + E)

    ### 4. Disease Transmission

    Each infectious individual randomly contacts nearby individuals.
    Susceptible contacts may become infectious depending on the
    selected transmission probability.

    Newly infected individuals cannot transmit the disease until
    the following day.

    ### 5. Vaccination and Vaccine Effectiveness

    Vaccination rate determines how many initially susceptible
    individuals receive the vaccine.

    Vaccine effectiveness determines how much vaccination reduces
    the probability of infection.

    Infection probability = Transmission probability × (1 − Vaccine effectiveness)

    Vaccinated individuals can become infected if vaccine effectiveness
    is below 100%. These are called breakthrough infections.

    ### 6. Recovery and Mortality

    At the end of the infectious period, each infectious individual
    either recovers or dies according to the selected mortality
    probability.

    Recovered and deceased individuals cannot contract or transmit
    the disease in this simplified model.

    ### Model Limitations

    Individuals remain at fixed locations. Recovery provides complete
    immunity. Vaccine effectiveness reduces susceptibility to infection
    but does not directly reduce mortality or infectiousness after infection.

    Mortality is determined at the end of the infectious period.

    This simulator is an educational model and is not intended
    to predict real-world outbreaks.
    """)