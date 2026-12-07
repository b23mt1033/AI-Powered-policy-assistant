import streamlit as st
from config import AUTH_ENABLED


def require_login():

    # Allow demo mode when authentication is disabled
    if not AUTH_ENABLED:
        st.sidebar.info("Running in Demo Mode")
        return

    # Check whether the user is authenticated
    if not st.user.is_logged_in:

        st.title("🔐 AI-Powered Policy Assistant")

        st.subheader("Welcome to the Policy Assistant")

        st.write(
            "Please sign in with your Google account "
            "to access the application."
        )

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:

            if st.button(
                "Sign in with Google",
                type="primary",
                use_container_width=True
            ):
                st.login("google")

        st.stop()

    # Display authenticated user details
    with st.sidebar:

        st.header("👤 User Profile")

        st.write(
            "Name:",
            st.user.get("name", "User")
        )

        st.write(
            "Email:",
            st.user.get("email", "Not available")
        )

        st.success("Authenticated")

        if st.button(
            "Logout",
            use_container_width=True
        ):
            st.session_state.clear()
            st.logout()

        st.divider()
