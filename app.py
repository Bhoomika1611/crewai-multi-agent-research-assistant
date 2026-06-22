import streamlit as st
from crew_setup import crew
import time
from litellm import RateLimitError

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Research Crew",
    page_icon="🤖",
    layout="wide"
)

# ---------------- HEADER ----------------
st.title("🤖 AI Multi-Agent Research System")
st.markdown("""
This application uses **three AI agents** working together:

1️⃣ **Research Agent** – Collects information about the topic  
2️⃣ **Analysis Agent** – Extracts key insights  
3️⃣ **Teacher Agent** – Explains the topic simply for students

Enter any topic and watch the agents collaborate.
""")

st.divider()

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Controls")

    topic = st.text_input(
        "Enter Topic",
        placeholder="Artificial Intelligence, Climate Change, Blockchain..."
    )

    run_button = st.button("🚀 Run AI Crew")

    st.divider()

    st.markdown("""
### ℹ️ About This Project

This project demonstrates a **Multi-Agent AI System using CrewAI**.

Each agent has a specific responsibility:

• 🔎 Research Specialist  
• 📊 Data Analyst  
• 👨‍🏫 Teacher

They work together to produce a final explanation.
""")

# ---------------- AGENT OUTPUT SECTIONS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🔎 Research Agent")
    research_output = st.empty()

with col2:
    st.subheader("📊 Analysis Agent")
    analysis_output = st.empty()

with col3:
    st.subheader("👨‍🏫 Teacher Agent")
    summary_output = st.empty()

st.divider()

# ---------------- RUN CREW ----------------
if run_button:
    if not topic:
        st.warning("⚠️ Please enter a topic first.")
    else:
        progress = st.progress(0)

        with st.spinner("🤖 AI Agents are working..."):
            try:
                # Step 1: Simulate agent progress
                progress.progress(20)
                research_output.info("Researching the topic...")
                time.sleep(1)

                progress.progress(40)
                analysis_output.info("Analyzing the findings...")
                time.sleep(1)

                progress.progress(60)
                summary_output.info("Preparing explanation...")
                time.sleep(1)

                # Step 2: Run CrewAI safely
                try:
                    result = crew.kickoff(inputs={"topic": topic})
                except RateLimitError:
                    st.error("❌ Groq API rate limit reached. Please wait a minute and try again.")
                    st.stop()
                except Exception as e:
                    st.error("❌ Error running the AI crew")
                    st.code(str(e))
                    st.stop()

                # Step 3: Safely extract agent outputs
                if hasattr(result, "tasks_output") and len(result.tasks_output) >= 3:
                    research_text = result.tasks_output[0].raw
                    analysis_text = result.tasks_output[1].raw
                    summary_text = result.tasks_output[2].raw
                else:
                    st.error("❌ AI crew did not return results. Try again later.")
                    st.stop()

                progress.progress(100)

                # ---------------- DISPLAY OUTPUT ----------------
                research_output.success("Research Completed")
                st.markdown("### 🔎 Research Findings")
                st.markdown(research_text)

                st.divider()

                analysis_output.success("Analysis Completed")
                st.markdown("### 📊 Key Insights")
                st.markdown(analysis_text)

                st.divider()

                summary_output.success("Explanation Ready")
                st.markdown("### 👨‍🏫 Student-Friendly Explanation")
                st.markdown(summary_text)

                # ---------------- DOWNLOAD REPORT ----------------
                full_report = f"""
RESEARCH OUTPUT
-----------------
{research_text}

ANALYSIS OUTPUT
-----------------
{analysis_text}

FINAL EXPLANATION
-----------------
{summary_text}
"""
                st.divider()

                st.download_button(
                    "⬇️ Download Full Report",
                    full_report,
                    file_name="ai_research_report.txt"
                )

            except Exception as e:
                st.error("❌ Unexpected error occurred")
                st.code(str(e))

# ---------------- FOOTER ----------------
st.divider()
st.markdown("""
### 🧠 AI Research Crew

Built with:

• CrewAI Multi-Agent Framework  
• Groq LLM (Llama 3.1)  
• Streamlit UI

This project demonstrates how **multiple AI agents collaborate to solve a task step-by-step.**
""")