import pandas
import sqlalchemy


from database import db_url, init

#db init
init()

#insert
engine = sqlalchemy.create_engine(db_url)

df = pandas.read_csv('./data/data.csv')
df.columns = df.columns.str.strip()
df = df.drop_duplicates(subset=['student_id'], keep='first')
df.to_sql('students', con=engine, if_exists='append', index=False)