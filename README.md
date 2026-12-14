# Grant Barker 
### Computer Science ePortfolio | Southern New Hampshire University

## Professional Self-Assessment

The first coding project I ever wrote at Southern New Hampshire University was a Python game about taking my dog for a walk. His name is Mishka and is a very important part of my life, so I thought it was fitting for my final project to both, show how I have grown my skills and incorporate Mishka into a very important part of my life. Originally, you would type a direction in a text box and go through rooms and collect items. If you stumbled upon the backyard prior to collecting all of the items, you would lose. If you collected all of the items prior to reaching him, you could take him for a walk. 

In my review I found many different ways to enhance the game. I made the game have differing maps, with differing item locations, while keeping the items reachable prior to reaching the backyard. I also thought it would be helpful to incorporate a database to save game states, load them and view some stats about past games. Throughout this process I have found myself thinking of the end user more. This was in terms of who the game is built for, how they would play it, what possible gaps were and how I could test the game to ensure it played how I had intended.

My goal is to become a data analyst. I am in the training field at my current job and deal with money, training allocations and realize the need for more data analysis within my field. I currently have begun a project utilizing Power BI as well as Vantage to allow leaders to make decisions based on real, live data. All of the people in my organization use this data for different things, but utilizing a single source document allows them to make decisions utilizing the same, accurate data.

Throughout the Power Bi and Vantage project, I have found that I am not an expert in all fields of my employer. I have worked with several different people that are in different fields than me and have collaborated with them throughout the creation process, as well as refinement. A logistician, I have found, looks for money in different ways than a Human Resource worker. I have had to tailor what information I have displayed and found the best way to do so is to put myself into their shoes. I asked myself questions like, "What do they need this information for?", "Who is going to view this data?", "What would I want to emphasize?" This helped me create a product that is best used and accepted by the majority.

Throughout my time in college, I have learned it is very important to view things from the user's point of view. In CS465, I tested a travel website by editing, updating and deleting trips. It was very important that all of the details were correct because if someone booked a package, they should receive what they purchased. As a data analyst, this is also important because hundreds of people currently rely on my reports for data and decision making. If the results are incorrect, I am contributing to, potentially, hundreds of errors and decisions being made on false data. 

In the Mishka Dog Walking game, I used a breadth-first search to ensure that players could reach all six items prior to entering the backyard. I also protected the save data and utilized SQLite to store the game state, ensuring any errors would not corrupt the current game, and previous saves.

This portfolio contains the original game, my code review, the enhanced version and the milestones throughout. This project has shown my growth throughout my coursework.

## Portfolio Contents

[Code Review Video](https://youtu.be/1Q099E_MHmw) · [Original Game](https://github.com/ghbarker/ghbarker.github.io/blob/main/Original%20Mishka%20Walk%20Game.py) · [Enhanced Game Files](https://github.com/ghbarker/ghbarker.github.io/tree/main/Enhanced%20Game)

- [Software Design and Engineering](#software-design-and-engineering) ([Word](Narratives/Milestone%20Two%20Barker.docx))
- [Algorithms and Data Structures](#algorithms-and-data-structures) ([Word](Narratives/Milestone%20Three%20Barker.docx))
- [Databases](#databases) ([Word](Narratives/Milestone%20Four%20Barker.docx))


## Final Project: The Mishka Dog-Walking Game

I plan to add a graphical interface to the game. As well as a randomizer to the map so that users could play it multiple times with differences. Finally, I plan to add a SQLite database so that users can save their game and look at their game history.

## Software Design and Engineering

My selected artifact is the Mishka Dog-Walking Game. I chose this because it was the first thing I had ever coded and I wanted to see how much I could improve based on my new knowledge. It was from IT-140, May-June of 2025, and it features my dog, Mishka. Originally, the user would play this game by moving through the rooms and finding six required items to be picked up prior to getting Mishka to go on a walk. I planned to separate the game logic into classes and add a graphical interface that shows the layout as a user goes room to room. 


I chose this artifact and intend for it to specifically highlight my skills and abilities in creating object-oriented programming software along with maintainable code. This is a large contrast to how the code was originally created in my first ever software class. The application was enhanced by separating it into three files, room.py, game.py and gui.py. The room class now stores the information about each room. This includes the exits, items and map positions. The game class now manages the game’s movement, inventory, exploration and status. The gui class now displays the room, inventory and the explored map. It also gives the player buttons for the game’s movement, inventory and starting the game.


In Module One, I planned to meet the course outcomes three and four. With my enhancement I have designed and evaluated the enhancement that will allow the game to have a graphical interface and tested each edge case. I also applied object-oriented programming to allow for better maintainability and better adherence to the best practices. This enhancement has been made, and later enhancements will include randomized maps and database functionality. 
While creating this enhancement and the process of modifying the game, I learned the necessity of attention to detail. Throughout my iterations I found that some of my indentations and code placement were incorrect. I accidentally placed the pickup method inside of the movement method. Testing my work and going back through each piece allowed me to better understand where items need to be placed and get a better feel for understanding why placement and care matters. 

## Algorithms and Data Structures

My selected artifact is the Mishka Dog-Walking Game. I chose this because it was the first thing I had ever coded and I wanted to see how much I could improve based on my new knowledge. It was from IT-140, May-June of 2025, and it features my dog, Mishka. Originally, the user would play this game by moving through the rooms and finding six required items to be picked up prior to getting Mishka to go on a walk. I planned to add randomized room and item location generation and a search to ensure that each map generated can actually be won.


I chose this artifact and intend for it to specifically highlight my skills and abilities in creating algorithms and utilize data structure to support the solution. The original game had a static map and static item locations; this enhancement aims to keep the game fresh by changing where the items are located and the map that is generated. 


Now, the rooms and their connections form a graph to support the generation. Dictionaries are utilized to store the rooms and their exits or entrances. Breadth-first search utilizes a queue of rooms that need to be checked and a set of rooms that have been visited. It does not go into Mishka’s room until the end to ensure the game can be winnable. If no playable map is found within 100 attempts, the game uses the fallback, original map.


In Module One, I planned to meet the course outcomes three and four. With my enhancement I have designed and tested the enhancement that uses a graph that checks whether the generated maps are playable. I chose to limit how many tries the generator is allowed to try to create a playable map to 100 to ensure that it wouldn’t go into an unbreakable loop. I used dictionaries, lists, sets and a randomizer to add this feature. This enhancement has been made, and later enhancements will include database functionality. 


While creating this enhancement and the process of modifying the game, I learned a lot about vertices and the difference between a normal graph and the code’s coordinates, like north requiring the y to decrease by 1 instead of increase. Throughout my iterations I found that some of my indentation was incorrect. I accidentally left the positioning, connecting and checking outside of the loop. Once I moved it inside the code worked as it should. I tested that the game had produced winnable games and that the maps and the item locations were changing. 

## Databases

My selected artifact is the Mishka Dog-Walking Game. I chose this because it was the first thing I had ever coded and I wanted to see how much I could improve based on my new knowledge. It was from IT-140, May-June of 2025, and it features my dog, Mishka. Originally, the user would play this game by moving through the rooms and finding six required items to be picked up prior to getting Mishka to go on a walk. I planned to add a database that players could save a game and view their previous gameplay results.


I chose this artifact and intend for it to specifically highlight my skills and abilities in creating databases utilize SQLite and SQLAlchemy. I created four tables for game sessions, their rooms, its connections and its items. The database stores the game state and allows for a save, load and an analysis of previously played games. If a user completes a game, it is saved automatically and the history shows some statistics on their gameplay.


Throughout the process of this enhancement, I have demonstrated the course outcomes three, four and five. I organized the game’s information, so that saving the game allowed that same game to be restored. I utilized SQLAlchemy to manage the tables and queries through Python and SQLite keeps the database in a local file. I also added game validation, foreign keys and transactions to ensure that saving the game and restoring worked correctly. This should enhance the user experience by the save not becoming corrupt or being loaded incorrectly. 


Throughout my time working on this, I figured out that I had a lot of work to do to ensure the games would save correctly, not only did I need to save where the player was, but I needed to save every detail about the game in the database. I also wanted to ensure that saved games that weren’t completed wouldn’t ruin the game or the user’s experience. This allows users to rollback to a completely saved game instead of a corrupt or incomplete one.


One challenge was keeping the database methods in the correct place and maintaining consistent indentation. I also initially imported declarative_base from the wrong SQLAlchemy module. These issues really opened my eyes and allowed me to work through the issues for a better understanding. I tested valid saves, rejected invalid move counts and room values, and checked that loading restored the saved map, items, and progress. I also tested the history calculations with known results. Two wins and one loss produced a 66.67% win rate. These checks helped me confirm that the database features were working as intended.
