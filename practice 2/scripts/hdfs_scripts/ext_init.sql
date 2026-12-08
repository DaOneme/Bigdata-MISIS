CREATE EXTERNAL TABLE IF NOT EXISTS students (
    id          INT,
    name        STRING,
    fio         STRING,
    student_id  INT,
    course      INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/user/hive/students'
TBLPROPERTIES ("skip.header.line.count"="1");