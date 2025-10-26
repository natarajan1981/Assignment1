import streamlit  as st
import mysql.connector
import pandas as pd
from datetime import date,time,timedelta
import matplotlib.pyplot as plt
connection=mysql.connector.connect(
                host='localhost',
                user='root',
                password='root'
            )

cursor=connection.cursor()

query="use checkpost2"

cursor.execute(query)

r=st.sidebar.radio("Navigation",["Home","Log Insights"])

if(r=="Home"):
    st.title("WELCOME TO STREAMLIT APPLICATION")
    query="select * from policelogs2"
    cursor.execute(query)
    data=cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    df=pd.DataFrame(data,columns=columns)
    df['stop_time']=df['stop_time'].dt.components.apply(
    lambda x: f"{x['hours']:02}:{x['minutes']:02}:{x['seconds']:02}", axis=1)
    st.write(df)
    st.header("Key Insights")
    col1,col2,col3,col4=st.columns(4,gap='large')
    with col1:
            st.markdown("### Logs")
            query="select count(*) from policelogs2"
            cursor.execute(query)
            for db in cursor:
                x=list(db)
            st.markdown(f"""<h4 style='color:green;'> {x[0]} </h4>""",True)
    with col2:
            st.markdown("### Arrest  ")
            query="select count(*) from policelogs2 where stop_outcome='Arrest'"
            cursor.execute(query)
            for db in cursor:
                x=list(db)
            st.markdown(f"""<h4 style='color:red;'> {x[0]} </h4>""",True)
    with col3:
            
            query="select count(*) from policelogs2 where stop_outcome='Warning'"
            cursor.execute(query)
            for db in cursor:
                x=list(db)
            st.markdown(f"""<h3>Warning</h3><h4 style='color:blue;padding:8px';> {x[0]} </h4> """,True)       
    with col4:
            st.markdown("### Ticket ")
            query="select count(*) from policelogs2 where stop_outcome='Ticket'"
            cursor.execute(query)
            for db in cursor:
                x=list(db)
            st.markdown(f"""<h4 style='color:yellow;'> {x[0]}</h4> """,True)
    
                 

if(r=="Log Insights"):
            st.title("🚓 Real time monitoring and insights for law enforcement")
            st.header("Police logs overview")
            

            

            
            

            st.header("Medium Level Insights")
            query_select1=st.selectbox("Select a Medium level Query",
                                      [' the top 10 vehicle_Number involved in drug-related stops',
                                       'most frequently searched vehicles','driver age group had the highest arrest rate',
                                       ' gender distribution of drivers stopped in each country', 
                                        'time of day sees the most traffic stops','the average stop duration for different violations',
                                        ' stops during the night more likely to lead to arrests',
                                        'Which violations are most associated with searches or arrests',
                                        ' violations are most common among younger drivers (<25)',
                                        'Is there a violation that rarely results in search or arrest',
                                        'Which countries report the highest rate of drug-related stops', 
                                        'arrest rate by country and violation',
                                        'Which country has the most stops with search conducted?'])
            

            query_map1={
                   ' the top 10 vehicle_Number involved in drug-related stops':'select vehicle_number as vehicle_number from policelogs2 where drugs_related_stop=True Limit 10',
                   'most frequently searched vehicles':'Select vehicle_number as vehicle_number,count(*) as total_searches from policelogs2 where search_conducted=True group by vehicle_number limit 10',
                   'driver age group had the highest arrest rate':'Select driver_age as driver_age,count(*) as total_arrest from policelogs2 where is_arrested=True group by driver_age order by count(*) desc',
                   ' gender distribution of drivers stopped in each country':'Select country_name,driver_gender,count(*) as total_count from policelogs2 where search_type="Vehicle Search" group by country_name,driver_gender',
                   'time of day sees the most traffic stops':'select stop_time,count(*) as total_vehicle_stopped from policelogs2 group by stop_time',
                   'the average stop duration for different violations':'select stop_duration,violation,count(*) as total_stops from policelogs2 group by stop_duration,violation',
    ' stops during the night more likely to lead to arrests': 
    "SELECT IF(night_count > day_count, 'Yes', 'No') AS night_Arrest "
    "FROM ("
    "  SELECT "
    "    (SELECT COUNT(*) FROM policelogs2 WHERE is_arrested = TRUE AND stop_time BETWEEN '18:00:00' AND '23:59:59') AS night_count, "
    "    (SELECT COUNT(*) FROM policelogs2 WHERE is_arrested = TRUE AND stop_time NOT BETWEEN '18:00:00' AND '23:59:59') AS day_count"
    ") AS counts"

,
                   'Which violations are most associated with searches or arrests':'select violation,count(*) as search_arrest_total from policelogs2  where search_type="Vehicle Search" or is_arrested is True group by violation',
                   ' violations are most common among younger drivers (<25)':'select violation,count(*) as most_violation_count from policelogs2 where driver_age < 25 group by violation order by most_violation_count  desc limit 1',
                   'Is there a violation that rarely results in search or arrest':'select violation ,count(*) as least_violation_count from policelogs2  where search_type="Vehicle Search" or is_arrested is True group by violation order by least_violation_count asc limit 1',
                   'Which countries report the highest rate of drug-related stops':'select country_name,count(*) as drug_related_count from policelogs2 where drugs_related_stop is True group by country_name order by drug_related_count desc limit 1',
                   'arrest rate by country and violation':'select country_name,violation,count(*) as arrest_rate from policelogs2 group by violation,country_name order by  arrest_rate desc',
                   'Which country has the most stops with search conducted?':'select country_name,count(*) as total_search_conducted from policelogs2 where search_conducted is True group by country_name order by total_search_conducted desc limit 1',



                   
            }
            
            button1= st.button("Run the Medium query")
            if button1==True:
            
                        query=query_map1[query_select1]
                        cursor.execute(query)
                        data=cursor.fetchall()
                        columns = [desc[0] for desc in cursor.description]
                        df=pd.DataFrame(data,columns=columns)
                        st.write(df)
 
                    

            st.header("Complex Level Insights")
            query_select2=st.selectbox("Select a Complex level Query",['Yearly Breakdown of Stops and Arrests by Country ','Time Period Analysis of Stops (Joining with Date Functions) , Number of Stops by Year,Month, Hour of the Day','Driver Violation Trends Based on Age and Race ','Violations with High Search and Arrest Rates (Window Function)','Driver Demographics by Country (Age, Gender, and Race)','Top 5 Violations with Highest Arrest Rates'])
            query_map2={
                    'Top 5 Violations with Highest Arrest Rates':'Select violation,count(*) as highest_arrest_rate_count from policelogs2 where is_arrested is True group by violation order by highest_arrest_rate_count desc limit 5',
                    'Driver Demographics by Country (Age, Gender, and Race)':"""select country_name,driver_gender,driver_race,case when driver_age  between 0 and 18 then '0-18' when driver_age  between 19 and 40 then '19-40' when driver_age between 41 and 60 then '41-60' else '60+' end as age_group,count(*) as age_group_count from policelogs2 group by country_name,driver_age,driver_gender,driver_race""",
                    'Violations with High Search and Arrest Rates (Window Function)':"""select violation,count(*) as count_number from policelogs2 where search_type='Vehicle Search' and is_arrested is true group by violation order by count_number desc limit 1""",
                    'Driver Violation Trends Based on Age and Race ':'select driver_age,driver_race,violation,count(*) from policelogs2 group by driver_age,driver_race,violation',
                    'Time Period Analysis of Stops (Joining with Date Functions) , Number of Stops by Year,Month, Hour of the Day':'SELECT EXTRACT(YEAR FROM stop_date) AS stop_year, EXTRACT(MONTH FROM stop_date) AS stop_month,EXTRACT(HOUR FROM stop_date) AS stop_hour, COUNT(*) AS total_stops FROM policelogs2 GROUP BY  EXTRACT(YEAR FROM stop_date), EXTRACT(MONTH FROM stop_date), EXTRACT(HOUR FROM stop_date) ORDER BY stop_year, stop_month, stop_hour',
                    'Yearly Breakdown of Stops and Arrests by Country ':'SELECT country_name,EXTRACT(YEAR FROM stop_date) AS stop_year,COUNT(*) AS total_stops,SUM(is_arrested) AS total_arrests FROM policelogs2 GROUP BY country_name, EXTRACT(YEAR FROM stop_date) ORDER BY stop_year, total_stops DESC'
            }
            button2=st.button("Run the Complex query")
            if(button2==True):
                        query=query_map2[query_select2]
                        cursor.execute(query)
                        data=cursor.fetchall()
                        columns = [desc[0] for desc in cursor.description]
                        df=pd.DataFrame(data,columns=columns)
                        st.write(df)
                    
            
            st.header("Add new police log & Predict outcome and violation")
            stop_date=st.date_input("Stop_date")
            stop_time=st.time_input("Stop_time")
            country_name=st.text_input("Country_name")
            
            Driver_gender=st.selectbox("Driver_gender",['M','F'],index=1)
            Driver_age=st.number_input("Driver_age",step=1)

            Driver_Race=st.text_input("Driver_Race")
            Violation=st.selectbox("Violation",['Speeding','DUI','Other'])

            Search_Conducted=st.selectbox("Search_Conducted",[True,False])
            Search_Type=st.selectbox("Search_Type",['Vehicle Search','Frisk'])
            Stop_Outcome=st.selectbox("Stop_Outcome",['Arrest','Ticket','Warning'])

            Is_arrested=st.selectbox("Is_arrested",[True,False])
            Stop_duration=st.selectbox("Stop_duration",["0-15 Min","16-30 Min","30+ Min"])
            Drug_Related_stop=st.selectbox("Drug_Related_stop",[True,False])
            Vehicle_Number=st.text_input("Vehicle_Number")

            if st.button("Predict stop outcome and violation"):
                    query="Insert into policelogs2 values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                    data=[(stop_date,stop_time,country_name,Driver_gender,Driver_age,Driver_Race,Violation,Search_Conducted,Search_Type,Stop_Outcome,Is_arrested,Stop_duration,Drug_Related_stop,Vehicle_Number)]
                    cursor.executemany(query,data)
                    connection.commit()
                    st.success("submitted successfully")
                    if(Driver_gender=="M"):
                            Driver_gender="Male"
                    else:
                            Driver_gender="Female"
                    if(Search_Conducted==True):
                            Search_Conducted="Search was conducted"
                    else:
                            Search_Conducted="No search was conducted"
                    if(Drug_Related_stop==True):
                            Drug_Related_stop="was drug_related"
                    else:
                            Drug_Related_stop="was not Drug_related"
                    if(Stop_Outcome=="Arrest"):
                            Stop_Outcome="He was arrested"
                    elif(Stop_Outcome=="Ticket"):
                            Stop_Outcome="He received a ticket"
                    else:
                            Stop_Outcome="He received a warning"
                    st.write(f'🚗 A {Driver_age}-year-old {Driver_gender} driver was stopped  for {Violation} at {stop_time}. {Search_Conducted}, and {Stop_Outcome}. The stop lasted {Stop_duration} and {Drug_Related_stop}.')
                    




            
