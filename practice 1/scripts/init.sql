CREATE TABLE IF NOT EXISTS students (
    id          SERIAL         PRIMARY KEY,
    name        VARCHAR(30)     NOT NULL,
    fio         VARCHAR(40),
    student_id  INT             UNIQUE NOT NULL
);