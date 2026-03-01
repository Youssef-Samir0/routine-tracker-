import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt


routine_FILE = "routine.csv"


def load_routine():
    if not os.path.exists(routine_FILE):
        return pd.DataFrame(columns=["Datetime", "hoppy", "time", "status", "Description"])
    return pd.read_csv(routine_FILE)


def save_routine(datetime, hoppy, time, status, description):
    hi = load_routine()
    new_entry = pd.DataFrame([[datetime, hoppy, time, status, description]], columns=["Datetime", "hoppy", "time", "status", "Description"])
    hi = pd.concat([hi, new_entry], ignore_index=True)
    hi.to_csv(routine_FILE, index=False)


def main():
    st.title(" Simple routine Tracer")

    
    datetime = st.date_input("Select Date")
    hoppy = st.text_area("enter hoppy")
    time = st.number_input("time in min", min_value=0.0 , step=10.0)
    status = st.selectbox("status",["pending" , "completed"])
    description = st.text_area("Description (Optional)")

    if st.button("Add rotine"):
        save_routine(datetime, hoppy, time, status, description)
        st.success(" added successfully!")

    
    st.subheader("routine History")
    hi = load_routine()
    
    if hi.empty:
        st.write("No routines recorded yet. Start tracing today!")
    else:
        st.dataframe(hi)

        
        total_time = hi["time"].sum()
        st.write(f"Total time: min{total_time:.3f}")

        
        hoppy_spending = hi.groupby("hoppy")["time"].sum()

        
        fig, ax = plt.subplots()
        hoppy_spending.plot(kind="bar", color="skyblue", ax=ax)
        plt.ylabel("")  
        plt.title("time Breakdown by hoppy")
        st.pyplot(fig)

if __name__ == "__main__":
    main()