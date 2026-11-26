create database if not exists job_trends;
use job_trends;

create table if not exists jobs (
    id int primary key,
    role varchar(30) not null,
    posted_date date not null,
    min_exp int not null,
    skills varchar(100) not null
);

insert ignore into jobs (id, role, posted_date, min_exp, skills)
values
    (1, 'Data Analyst', '2026-08-03', 0, 'SQL,Excel,Power BI'),
    (2, 'Data Analyst', '2026-08-12', 0, 'SQL,Excel'),
    (3, 'Data Scientist', '2026-08-16', 1, 'Python,SQL,Machine Learning'),
    (4, 'ML Engineer', '2026-08-22', 2, 'Python,PyTorch,Git'),

    (5, 'Data Analyst', '2026-09-02', 0, 'SQL,Power BI'),
    (6, 'Data Analyst', '2026-09-09', 1, 'SQL,Excel,Tableau'),
    (7, 'Data Analyst', '2026-09-15', 0, 'SQL,Python,Power BI'),
    (8, 'Data Scientist', '2026-09-18', 0, 'Python,SQL,Machine Learning'),
    (9, 'Data Scientist', '2026-09-24', 1, 'Python,Statistics,Machine Learning'),
    (10, 'ML Engineer', '2026-09-27', 1, 'Python,TensorFlow,Git'),

    (11, 'Data Analyst', '2026-10-02', 0, 'SQL,Excel,Power BI'),
    (12, 'Data Analyst', '2026-10-07', 0, 'SQL,Python,Power BI'),
    (13, 'Data Analyst', '2026-10-11', 1, 'SQL,Excel,Tableau'),
    (14, 'Data Analyst', '2026-10-15', 0, 'SQL,Excel'),
    (15, 'Data Scientist', '2026-10-18', 0, 'Python,Machine Learning,Statistics'),
    (16, 'Data Scientist', '2026-10-21', 2, 'Python,SQL,Machine Learning'),
    (17, 'ML Engineer', '2026-10-25', 0, 'Python,Machine Learning,Git'),
    (18, 'ML Engineer', '2026-10-29', 1, 'Python,PyTorch,Docker');

select * from jobs order by posted_date;