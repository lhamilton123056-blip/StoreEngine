DROP SCHEMA cuentan;
CREATE SCHEMA cuentant;

USE cuentanT;

CREATE TABLE accounts(
    IdAccount int AUTO_INCREMENT PRIMARY KEY,
    Namee VARCHAR(50) NOT NULL, 
    CellPhoneNumber VARCHAR(10) NOT NULL,
    Age INT(3) NOT NULL, 
    Email VARCHAR(100), NOT NULL, 
    Psw VARCHAR(20) NOT NULL, 
    ProfilePicture VARCHAR(200)
);

CREATE TABLE employees(){
    IdEmployed INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    IdCount INT NOT NULL,
    Rangee INT NOT NULL, 
    FOREIGN KEY(IdAccount) REFERENCES accounts(IdAccount)
};

CREATE TABLE category(
    IdCategory INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    Namee VARCHAR(20) NOT NULL
);

CREATE TABLE platforms(
    IdPlatform INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    Namee VARCHAR(20)
);

CREATE TABLE products(
    Code INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    Namee VARCHAR(50),
    Category INT NOT NULL,
    N_sales INT NOT NULL,
    Price FLOAT NOT NULL,
    Discount FLOAT(9),
    DiscountDeadline DATE,
    Stock VARCHAR(150),
    ImagePresentation VARCHAR(200),
    FOREIGN KEY(Category) REFERENCES Category(IdCategory)
);