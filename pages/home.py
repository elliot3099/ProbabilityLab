import streamlit as st

st.title("ProbabilityLab")

st.markdown(
    """
    ### An interactive exploration of probability theory
    
    Connecting mathematical concepts, visual intuition, 
    and computational experimentation
    """ 
)

st.divider()

learning, research = st.columns(2, gap="large")

with learning:
    with st.container(border=True):
        
        st.header("Learning Mode")
        
        st.write(
            """
            Explore probability through definitions, mathematical proofs, interactive visualizations, examples and experiments.
            """
        )
        
        st.markdown(
            """
            - Mathematical foundations
            - Visualizations
            - Theorems and counterexamples
            - Interactive demonstrations
            """
        )
        
        if st.button(
            "Enter Learning Mode",
            type="primary",
            width="stretch"
        ):
            st.switch_page("pages/sections.py")

with research:
    with st.container(border=True):
        
        st.header("Research Mode")
        
        st.write(
            """
            Investigate probabilistic models through numerical computation, simulation and statistical analysis.
            """
        )
        
        st.markdown(
            """
            - Monte Carlo experiments
            - Statistical estimation
            - Stochastic modeling
            - Reproducible research
            - Data analysis
            """
        )
        
        st.button(
            "Coming Soon",
            disabled=True,
            width="stretch"
        )
        
st.divider()

st.caption(
    "An educational project by [@elliot3099](https://github.com/elliot3099)"
)