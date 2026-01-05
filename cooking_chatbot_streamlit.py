"""StepCook - A Streamlit app for learning recipes step-by-step."""
from state import ensure_state
from ui_views import render_css, menu_view, steps_view
from recipes import RECIPES


def app():
    """Main Streamlit app for StepCook."""
    try:
        import streamlit as st
    except Exception:
        print("Streamlit is not installed. Install with: python -m pip install streamlit")
        return

    st.set_page_config(page_title='StepCook', layout='wide')

    ensure_state(st)
    render_css(st)

    # Sidebar controls
    st.sidebar.title('StepCook')
    lang_options = list(st.session_state.recipes.keys()) if 'recipes' in st.session_state else list(RECIPES.keys())
    lang = st.sidebar.radio('Language', options=lang_options, index=0, key='language_radio')
    st.session_state.language = lang

    st.sidebar.markdown('---')
    st.sidebar.write('Made with Streamlit — mirrors Furah features')

    # Route to the appropriate view
    if st.session_state.page == 'menu':
        menu_view(st)
    else:
        steps_view(st)


if __name__ == '__main__':
    app()

