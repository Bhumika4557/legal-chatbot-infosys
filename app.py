import streamlit as st
# import sqlite3
# from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Legal Advisory Chatbot",
    page_icon="⚖️",
    layout="wide"
)

# Initialize session state
# if 'logged_in' not in st.session_state:
#     st.session_state.logged_in = False
# if 'username' not in st.session_state:
#     st.session_state.username = None
# if 'chat_history' not in st.session_state:
#     st.session_state.chat_history = []

# Database setup
# def init_database():
#     """Initialize SQLite database"""
    # conn = sqlite3.connect('legal_bot.db')
    # c = conn.cursor()
    
    # Create users table
    # c.execute('''
    #     CREATE TABLE IF NOT EXISTS users (
    #         id INTEGER PRIMARY KEY AUTOINCREMENT,
    #         username TEXT UNIQUE NOT NULL,
    #         password TEXT NOT NULL,
    #         email TEXT UNIQUE NOT NULL,
    #         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    #     )
    # ''')
    
    # # Create queries table
    # c.execute('''
    #     CREATE TABLE IF NOT EXISTS queries (
    #         id INTEGER PRIMARY KEY AUTOINCREMENT,
    #         user_id INTEGER,
    #         query TEXT NOT NULL,
    #         response TEXT,
    #         ipc_sections TEXT,
    #         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    #         FOREIGN KEY (user_id) REFERENCES users (id)
    #     )
    # ''')
    
    # conn.commit()
    # conn.close()

# Authentication functions
# def signup_user(username, password, email):
#     """Register new user"""
#     try:
#         conn = sqlite3.connect('legal_bot.db')
#         c = conn.cursor()
#         c.execute('INSERT INTO users (username, password, email) VALUES (?, ?, ?)',
#                   (username, password, email))
#         conn.commit()
#         conn.close()
#         return True, "Account created successfully!"
#     except sqlite3.IntegrityError:
#         return False, "Username or email already exists!"

# def login_user(username, password):
#     """Login existing user"""
#     conn = sqlite3.connect('legal_bot.db')
#     c = conn.cursor()
#     c.execute('SELECT * FROM users WHERE username=? AND password=?',
#               (username, password))
#     user = c.fetchone()
#     conn.close()
    
    # if user:
    #     return True, "Login successful!"
    # return False, "Invalid username or password!"

# Placeholder chatbot function (will integrate GPT later)
# def get_legal_advice(query):
#     """Placeholder for GPT-3.5 integration"""
#     # TODO: Integrate with OpenAI GPT-3.5
#     response = f"Legal advice for: '{query}'\n\n[GPT Integration Pending]\n\nThis is a placeholder response. Once GPT-3.5 is integrated, you'll receive detailed legal advice here."
#     ipc_sections = "IPC Section 420, 406 (Example)"
#     return response, ipc_sections

# Main App
def main():
    # Initialize database
    # init_database()
    
    # Sidebar for authentication
    with st.sidebar:
        st.title("⚖️ Legal Advisory Bot")
        st.markdown("---")
        
        # if not st.session_state.logged_in:
        #     auth_option = st.radio("Choose an option:", ["Login", "Sign Up"])
            
        #     if auth_option == "Sign Up":
        #         st.subheader("📝 Create Account")
        #         new_username = st.text_input("Username", key="signup_user")
        #         new_email = st.text_input("Email", key="signup_email")
        #         new_password = st.text_input("Password", type="password", key="signup_pass")
        #         confirm_password = st.text_input("Confirm Password", type="password", key="signup_confirm")
                
        #         if st.button("Sign Up", use_container_width=True):
        #             if new_password != confirm_password:
        #                 st.error("Passwords don't match!")
        #             elif len(new_password) < 6:
        #                 st.error("Password must be at least 6 characters!")
        #             elif not new_username or not new_email:
        #                 st.error("All fields are required!")
        #             else:
        #                 success, message = signup_user(new_username, new_password, new_email)
        #                 if success:
        #                     st.success(message)
        #                     st.info("Please login with your credentials")
        #                 else:
        #                     st.error(message)
            
        #     else:  # Login
        #         st.subheader("🔐 Login")
        #         username = st.text_input("Username", key="login_user")
        #         password = st.text_input("Password", type="password", key="login_pass")
                
        #         if st.button("Login", use_container_width=True):
        #             if not username or not password:
        #                 st.error("Please enter both username and password!")
        #             else:
        #                 success, message = login_user(username, password)
        #                 if success:
        #                     st.session_state.logged_in = True
        #                     st.session_state.username = username
        #                     st.success(message)
        #                     st.rerun()
        #                 else:
        #                     st.error(message)
        
        # else:
        #     st.success(f"Welcome, {st.session_state.username}! 👋")
        #     if st.button("Logout", use_container_width=True):
        #         st.session_state.logged_in = False
        #         st.session_state.username = None
        #         st.session_state.chat_history = []
        #         st.rerun()
    
    # Main content area
    # if st.session_state.logged_in:
    #     st.title("⚖️ Legal Advisory Chatbot")
    #     st.markdown("*Get instant legal advice and relevant IPC sections*")
    #     st.markdown("---")
        
    #     # Chat interface
    #     st.subheader("💬 Ask Your Legal Question")
        
        # Display chat history
        # if st.session_state.chat_history:
        #     for chat in st.session_state.chat_history:
        #         with st.chat_message("user"):
        #             st.write(chat['query'])
        #         with st.chat_message("assistant"):
        #             st.write(chat['response'])
        #             if chat['ipc_sections']:
        #                 st.info(f"**Relevant IPC Sections:** {chat['ipc_sections']}")
        
        # User input
        # user_query = st.chat_input("Describe your legal issue here...")
        
        # if user_query:
        #     # Display user message
        #     with st.chat_message("user"):
        #         st.write(user_query)
            
            # Get response (placeholder)
            # with st.spinner("Analyzing your case..."):
            #     response, ipc_sections = get_legal_advice(user_query)
            
            # # Display assistant response
            # with st.chat_message("assistant"):
            #     st.write(response)
            #     st.info(f"**Relevant IPC Sections:** {ipc_sections}")
            
            # # Save to chat history
            # st.session_state.chat_history.append({
            #     'query': user_query,
            #     'response': response,
            #     'ipc_sections': ipc_sections
            # })
            
            # # Save to database
            # conn = sqlite3.connect('legal_bot.db')
            # c = conn.cursor()
            # c.execute('SELECT id FROM users WHERE username=?', (st.session_state.username,))
            # user_id = c.fetchone()[0]
            # c.execute('INSERT INTO queries (user_id, query, response, ipc_sections) VALUES (?, ?, ?, ?)',
            #           (user_id, user_query, response, ipc_sections))
            # conn.commit()
            # conn.close()
        
        # Additional features
        # with st.expander("📊 View Your Query History"):
        #     conn = sqlite3.connect('legal_bot.db')
        #     c = conn.cursor()
        #     c.execute('SELECT id FROM users WHERE username=?', (st.session_state.username,))
        #     user_id = c.fetchone()[0]
        #     c.execute('SELECT query, ipc_sections, created_at FROM queries WHERE user_id=? ORDER BY created_at DESC LIMIT 5',
        #               (user_id,))
        #     history = c.fetchall()
        #     conn.close()
            
        #     if history:
        #         for idx, (query, ipc, timestamp) in enumerate(history, 1):
        #             st.markdown(f"**{idx}. {query[:50]}...**")
        #             st.caption(f"IPC: {ipc} | Time: {timestamp}")
        #             st.markdown("---")
        #     else:
        #         st.info("No query history yet. Start asking questions!")
    
    # else:
        # Welcome screen for non-logged users
        # st.title("⚖️ Welcome to Legal Advisory Chatbot")
        # st.markdown("### Your AI-Powered Legal Assistant")
        
        # col1, col2, col3 = st.columns(3)
        
        # with col1:
        #     st.info("**🤖 AI-Powered Advice**\n\nGet instant legal guidance using GPT-3.5")
        
        # with col2:
        #     st.success("**📚 IPC Sections**\n\nRelevant Indian Penal Code sections for your case")
        
        # with col3:
        #     st.warning("**💼 Professional Support**\n\nConnect with legal advocates")
        
        # st.markdown("---")
        # st.markdown("### 🚀 Get Started")
        # st.markdown("Please **Login** or **Sign Up** from the sidebar to access the chatbot.")

# if __name__ == "__main__":
#     main()

import streamlit as st

st.title("⚖️ Legal Advisory Chatbot")

st.markdown("### Welcome to LegalBot!")
st.write("Please enter your legal query below 👇")

user_query = st.text_input("Enter your legal query:")

if st.button("Submit"):
   if user_query.strip() == "":
        st.warning("Please enter a query before submitting!")
   else:
        st.success(f"Your query: {user_query}")
        st.info("Response: [Placeholder for legal advice]")
