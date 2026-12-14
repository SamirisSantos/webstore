CREATE DATABASE IF NOT EXISTS Webstore
	CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE Webstore;

CREATE TABLE IF NOT EXISTS categorys (
	id_category INT AUTO_INCREMENT PRIMARY KEY,
	slug VARCHAR(100) NOT NULL UNIQUE,
	name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS brands (
	id_brand INT AUTO_INCREMENT PRIMARY KEY,
	name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS products (
	id INT PRIMARY KEY,
	title VARCHAR(255) NOT NULL,
	description TEXT,
	price DECIMAL(10,2) NOT NULL,
	id_category INT NOT NULL,
	id_brand INT NULL,
	FOREIGN KEY (id_category) REFERENCES categorys(id_category),
	FOREIGN KEY (id_brand) REFERENCES brands(id_brand)
);

CREATE TABLE IF NOT EXISTS reviews (
	id_review INT AUTO_INCREMENT PRIMARY KEY,
	id_product INT NOT NULL,
	rating TINYINT NOT NULL,
	comment VARCHAR(500),
	data DATETIME,
	name_reviewer VARCHAR(100),
	email_reviewer VARCHAR(150),
	FOREIGN KEY (id_product) REFERENCES products(id) ON DELETE CASCADE
	-- ON DELETE CASCADE: se um produto for apagado, as reviews dele são apagadas
	-- automaticamente (uma review não faz sentido sem o produto).
);
