USE bank_monitoring;

DROP TABLE IF EXISTS bank_data;

CREATE TABLE bank_data (

    id INT AUTO_INCREMENT PRIMARY KEY,

    age INT,

    job VARCHAR(50),

    marital VARCHAR(20),

    education VARCHAR(50),

    default_status VARCHAR(10),

    balance INT,

    housing VARCHAR(10),

    loan VARCHAR(10),

    contact VARCHAR(20),

    day INT,

    month VARCHAR(10),

    duration INT,

    campaign INT,

    pdays INT,

    previous INT,

    poutcome VARCHAR(20),

    deposit VARCHAR(10)

);
