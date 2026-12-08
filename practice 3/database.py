import psycopg2
import os
from dotenv import load_dotenv


load_dotenv()
DIR = f'{os.getcwd()}'

db_url = f"postgresql://{os.environ.get('POSTGRES_USER')}:{os.environ.get('POSTGRES_PASSWORD')}@localhost:5432/{os.environ.get('POSTGRES_DB')}"
db_connection = {"database" : os.environ.get('POSTGRES_DB'),
              "user" : os.environ.get('POSTGRES_USER'),
              "password" : os.environ.get('POSTGRES_PASSWORD'),
              "host" : 'localhost',
              "port" : '5432'
            }

def connect():
    conn_params = db_connection    
    return psycopg2.connect(**conn_params)

def read(script: str, dir: str = DIR, subdir: str = '') -> str:
    '''
    func return's .sql script from src/database/scripts folder\n
    for script you must enter "file_name.sql"\n
    for dir you must enter root dir. Usuall DIR will lead from /root to the main DB dir of project\n
    for subdir you must enter the dir between ../scripts and file_name.sql. This made for dir specification 
    '''
    
    with open(f'{dir}{subdir}/{script}', 'r') as f:
        return f.read()

def init():
    conn = connect()
    
    with conn.cursor() as cur:
        cur.execute(read('scripts/init.sql'))
        cur.execute(read('scripts/insert.sql'))

    conn.commit()  


if __name__ == "__main__":
    init()