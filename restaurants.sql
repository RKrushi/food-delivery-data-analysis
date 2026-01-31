-- Restaurant Master Data
CREATE TABLE IF NOT EXISTS restaurants (
    restaurant_id INTEGER PRIMARY KEY,
    restaurant_name TEXT NOT NULL,
    city TEXT NOT NULL,
    cuisine TEXT NOT NULL,
    rating REAL NOT NULL
);

INSERT INTO restaurants (restaurant_id, restaurant_name, city, cuisine, rating) VALUES
(201, 'Spice Paradise', 'Mumbai', 'Indian', 4.5),
(202, 'Dragon Wok', 'Delhi', 'Chinese', 4.2),
(203, 'Pasta House', 'Bangalore', 'Italian', 4.7),
(204, 'Tandoor Nights', 'Delhi', 'Indian', 4.3),
(205, 'Sushi Bay', 'Hyderabad', 'Japanese', 4.8),
(206, 'Biryani Express', 'Pune', 'Indian', 4.1),
(207, 'Burger Street', 'Bangalore', 'American', 3.9),
(208, 'Thai Orchid', 'Mumbai', 'Thai', 4.6),
(209, 'Pizza Corner', 'Bangalore', 'Italian', 4.0),
(210, 'Curry Leaf', 'Delhi', 'Indian', 4.4),
(211, 'Taco Fiesta', 'Pune', 'Mexican', 3.8);
