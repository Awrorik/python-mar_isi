import streamlit as st

st.title("Конвертер величин")
user_name = st.text_input("какую величину хотите конвертировать :red[Довжину] або :orange[Температуру]?")
if user_name == "Довжину":
    st.write("вы выбрали Довжину")
    value = st.number_input("Введите значение в :green[метрах]:")
    st.write(f"вы ввели {value} Метров")
    st.write(f" {value} :green[Метров] = {value *100} :blue[сантиметров]")
  
    st.write(":yellow[Можно 12 баллов ]")  
    st.image("photo_2026-10-21_20-48-15.jpg")

elif user_name =="Температуру":
    st.write("вы выбрали Температуру") 
    value = st.number_input("Введите значение в градусах Цельсия:")
    st.write(f"вы ввели {value} Градусов Цельсия")
    st.write(f" {value} :red[Градусов Цельсия] = {value * 9/5 +32 } :blue[Градусов Фаренгейта]")
    st.write(":yellow[Можно кристалик и 12 баллов :) ]")   
    st.image("photo_2026-10-21_20-48-15.jpg")
    

else:
    st.write("!Сначала напишите вверху! величину для конвертации!: Довжину або Температуру")
    

