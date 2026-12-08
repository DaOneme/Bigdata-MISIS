CREATE TABLE IF NOT EXISTS students (
    id SERIAL,
    name VARCHAR(40),
    surname VARCHAR(40),
    age INT,
    student_id INT UNIQUE
);

