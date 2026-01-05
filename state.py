"""Session state management for StepCook."""


def ensure_state(st):
    """Initialize all required session state variables."""
    if 'page' not in st.session_state:
        st.session_state.page = 'menu'
    if 'language' not in st.session_state:
        st.session_state.language = 'English'
    if 'dish' not in st.session_state:
        st.session_state.dish = None
    if 'completed_recipes' not in st.session_state:
        st.session_state.completed_recipes = []
    if 'cooking_hours' not in st.session_state:
        st.session_state.cooking_hours = 0
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 0
    if 'chat_messages' not in st.session_state:
        st.session_state.chat_messages = []
    if 'chat_input' not in st.session_state:
        st.session_state.chat_input = ''
    if 'orders' not in st.session_state:
        st.session_state.orders = []
    if 'shopping_list' not in st.session_state:
        st.session_state.shopping_list = []
