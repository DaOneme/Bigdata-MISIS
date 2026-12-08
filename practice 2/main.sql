SELECT * FROM students
ORDER BY id;


SELECT count(id) AS Amount, course FROM students
GROUP BY course;