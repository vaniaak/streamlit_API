import streamlit as st
import app_api
import app_db

st.title('API and DATABASE Project')

option = st.sidebar.selectbox('Enter Your Option', 
    ('MOVIE API CALL BY ID', 'MOVIE API CALL BY NAME',
     'INSERT BY USER' ,'ADD MOVIE FROM API', 'DELETE BY ID' , 'UPDATE','SHOW ALL MOVIES'))

if option == 'MOVIE API CALL BY ID':

    movie_id = st.number_input('Enter movie id', min_value=1)
    if st.button('Show Info'):
        result = app_api.get_movieinfo(movie_id)
        if result != 'ERROR':
            st.write(result)
        else:
            st.error('Your Movie ID is Wrong')

elif option == 'MOVIE API CALL BY NAME':

    movie_name = st.text_input('Enter movie name')
    if st.button('Show Info by Name'):
        result = app_api.get_movieinfo_byName(movie_name)
        if result != 'ERROR':
            st.write(result)
            st.balloons()
        else:
            st.error('Your Movie ID is Wrong')

elif option == 'INSERT BY USER':
    title = st.text_input('enter title of movie')
    year = st.text_input('enter year of movie')
    country = st.text_input('enter country of movie')
    imdb_rate = st.number_input('enter rate of movie', min_value=1.0)
    
    if st.button('ADD TO DB'):
        app_db.create_table()
        app_db.insret_record(title, year, country, imdb_rate)
        st.success('ADD TO DB SUCCESSFULLY')


elif option == 'DELETE BY ID':
    x = st.text_input('enter your id: ')
    result = app_db.delete_record_by_id(x)


elif option == 'UPDATE':
    id = st.number_input('enter your id: ' , step=1)
    
    title = st.text_input('enter your title: ')
    year = st.text_input('enter your year: ')
    country = st.text_input('enter your country: ')
    imdb_rate = st.number_input('enter your imdb_rate: ', min_value=1)
    
    st.button('Update', on_click=app_db.update_record_by_id,args=(id,title, year, country, imdb_rate))

elif option == 'SHOW ALL MOVIES':
    data = app_db.select_all_records()

    if data:
        for x in data:
            st.write(x)
    else:
        st.warning('No data found')


elif option == 'ADD MOVIE FROM API':
    x = st.text_input('enter your movie name: ')
    result = app_db.add_movie_from_api(x)
    st.button('Add movie', on_click=app_db.add_movie_from_api,args=(x))