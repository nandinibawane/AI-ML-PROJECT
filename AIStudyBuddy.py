import streamlit as st
import os

import google.generativeai as genai


#Please enter your GOOGLE_API_KEY******************


#GOOGLE_API_KEY="your_Google_api_key"



genai.configure(api_key=GOOGLE_API_KEY)

model=genai.GenerativeModel("gemini-2.5-flash")



st.title("📚AI Study Buddy")

menu=st.sidebar.selectbox("🔥Choose Feature",  ["Select","📝Explain Topic" , "📌Summarise Notes"  , "💡Generate Quiz"  , "🎯Most Important PYQs"]  )




# Introduction / Description
if menu=="Select":

    st.write("""
            <br><br>
    Welcome to <h4><b>📚AI Study Buddy</b></h4>
            
    This app is designed to make your study sessions smarter and faster✨✨. <br>
    You can perform one task at a time from the options below.<br>

    <h2>🚀🚀Available Features</h2><br>
            
    📝<b>Explain Topic</b>    -Get clear explanations for any topic you want to study.<br>
    📄<b>Summarise Notes</b>   -Convert long notes into concise summaries for quick revision.<br>
    ❓<b>Quiz Generator</b>     -Create quizzes from your study material to test your knowledge.<br>
    🎯<b>Most Important PYQ</b>  -Focus on the most relevant previous year questions for exam preparation.<br>

    <h2>💡How to Use</h2><br>
    - Select the feature you want to use.<br>
    - Enter your content or topic in the input box .<br>
    - Click <b>Run Feature</b> to get the results.<br>
    """,unsafe_allow_html=True)








elif menu=="📝Explain Topic":
   

    st.markdown("<br><br><h2><b>📝📝 Concept Explainer </b></h2>",unsafe_allow_html=True)
        
    topic=st.text_input("Enter topic")
    subject=st.sidebar.text_input("Enter Subject if any")
    course=st.sidebar.text_input("Enter Course and branch if exist" ,placeholder="Eg.B.Tech-CSE,Bsc")
        
    year=st.sidebar.text_input(" Year of Study")
        
    level=st.sidebar.selectbox("Difficulty Level",["Beginner","Intermediate","Advanced"])

    if st.button("Generate Explaination"):
        with st.spinner("⏳ Processing, please wait..."):

            prompt=f"""Explain {topic} in {subject} for a {year} students pursuing {course}.
            Difficult level:{level}
            Structure the answer as:
            1. Concept explanation (aligned to university level)
            2. Practical or real-world example
            3. Key points (bullet format)
            4. Important terms to remember,structured format with gaps,separate lines
            5. add emojis to make it attractive and flow with ordering
            """
            response=model.generate_content(prompt)
            st.write(response.text)




elif menu == "📌Summarise Notes":

    st.markdown("<br><br><h2><b>📌📌 Notes Summariser</b></h2>", unsafe_allow_html=True)

    notes = st.text_area("Paste your notes")

    
    # Initialize Session State
    
    if "current_summary" not in st.session_state:
        st.session_state.current_summary = ""

    if "refine_done" not in st.session_state:
        st.session_state.refine_done = False


  
    # SUMMARISE BUTTON
    
    if st.button("Summarise"):
        with st.spinner("⏳ Processing, please wait..."):

                prompt = f"""
                Act as an expert summariser.
                Analyse the notes and generate:
                1. Clear bullet point summary concise but complete.
                2. Each topic should contain properly structured, formatted subpoints with short points.
                3. Add emojis in front of headings and subheadings  and adjust headings and suheadings font size clearly .
                4. Maintain flow and structure by numbered order.
                5. Correct spelling and grammatical mistakes.
                6. Avoid repetition.
                7. Improve readability with proper spacing.

                Notes:
                {notes}
                """

                response = model.generate_content(prompt)

                st.session_state.current_summary = response.text
                st.session_state.refine_done = False

                st.rerun()
                


    # DISPLAY SUMMARY
   
    if st.session_state.current_summary:

        st.markdown("<br><h2><b>📌 Summary</b></h2>", unsafe_allow_html=True)
        st.markdown(st.session_state.current_summary)


        # REFINE SECTION (Only Once)

        if not st.session_state.refine_done:

            st.sidebar.markdown("## 🔄 Refine Summary")

            st.sidebar.info(
                "✨ You can refine this summary **once** using AI. After that,further AI refinement won't be possible."
            )

            modify_instr = st.sidebar.text_area(
                "Suggest changes:",
                placeholder="Add more emojis, shorten points, improve clarity..."
            )

            if st.sidebar.button("Refine"):

                if modify_instr.strip() == "":
                    st.sidebar.warning("⚠️ Please enter refinement instructions.")
                else:
                    with st.spinner("⏳ Refining, please wait..."):

                        refine_prompt = f"""
                        Here is the current summary:
                        {st.session_state.current_summary}

                        User wants these changes:
                        {modify_instr}

                        Instructions:
                        1. Modify accordingly.
                        2. Keep all correct information.
                        3. Keep structured format.
                        4. Maintain logical numbering and spacing.
                        5. Add professional emojis where relevant.
                        """

                        response = model.generate_content(refine_prompt)

                        st.session_state.current_summary = response.text
                        st.session_state.refine_done = True

                        st.rerun()
                        

                    

        else:
            st.sidebar.warning("⚠️ You have **already refined** this summary once.")

        # Download Buttons
        st.sidebar.markdown("Download Notes")
        st.sidebar.download_button(
            label="📥Download",
            data=st.session_state.current_summary,
            file_name="Summarised_notes.txt",
            mime="text/plain"
        )




elif menu=="💡Generate Quiz":
    
                    
    st.markdown("<br><br><h2><b>💡💡Quiz Questions </b></h2>",unsafe_allow_html=True)
            

    topic=st.text_input("Quiz Topic")
    Subject=st.text_input("Subject")    

    if  st.button("Generate MCQs"):

        with st.spinner("⏳ Processing , please wait..."):    
                
            prompt =f"""You are an expert {Subject} educator and quiz generator. Create 5 multiple-choice questions (MCQs) on {topic}.

                        Rules:

                        Use intermediate-level academic language.
                        Each question must be short but complete.
                        Each question must have 4 options: A, B, C, D  each question, option  on separate line
                        Indicate the bold correct answer clearly and improve user readability and visual appearance.
                        Give a 2-3 sentence explanation with key words highlighted starting with a  new line.
                        Display content on separate lines with gaps wherever needed 
                        Focus on conceptual understanding, not memorization.
                        question numbers must be bold and visible
                        add professional emojis where appropriate.
                        Keep format consistent and clean.
                        show gap between two questions

                        Output Format (Do NOT change):

                        Q.1  Question statement in  bold text


                        A. Option A


                        B. Option B


                        C. Option C


                        D. Option D



                        Answer:    C. Option C


                        Explanation:   Brief explanation with highlighted key terms 

                        Repeat exactly for all 5 questions. """

            response=model.generate_content(prompt)
            st.write(response.text)   

            st.sidebar.download_button(
                label= "📥 Download ",
                data=response.text,
                file_name="Practice_MCQ.txt",
                mime="text/plain"
            )        
                






elif menu=="🎯Most Important PYQs"  :
       
        st.markdown("<br><br><h2><b>🎯🎯PYQ Analyser </b></h2>",unsafe_allow_html=True)

        
        Subject=st.text_input(" Enter Subject")    
        course=st.text_input("Enter course and branch",placeholder="Eg.B.Tech CSE,B.E AI-DS")  
        year=st.sidebar.text_input("Enter year of study")
        university=st.sidebar.text_input("Enter university")
            

        if  st.button("Generate PYQs"):
            with st.spinner("⏳ Processing, please wait..."):     

                prompt =f"""Analyze the previous year question papers of {university} branch and course{course} of {year} for the subject {Subject} . 
                Identify the most frequently asked and important questions.
                List them in order of frequency, highlighting key topics that appear repeatedly 
                Make it look attractive and easy to read for user.
                Avoid unnecessary information .
                maintain the flow and give in structured format.
                In end give a summary list of top 5 questions to study for exam.
                
                """

                response=model.generate_content(prompt)
                st.write(response.text)   

                st.sidebar.download_button(
                label= "📥 Download ",
                data=response.text,
                file_name="Important_PYQs.txt",
                mime="text/plain"
            )  



                

            

        
        
            
                            
        



        
        
