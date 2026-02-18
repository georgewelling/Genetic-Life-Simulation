# Genetic-Life-Simulation

This project is a biologically-inspired simulation engine that integrates Conway's Game of life, probabilistic genetic modelling and relational database design.

Each cell in a dynamic grid represents and organism with: 
- 23 simulated chromosomes (including sex chromosomes)
- Complementary DNA base pairing
- Real-world probability modelling of chromosomal conditions:
-   Trisomy 21 (Down Syndrome)
-   Trisomy 18 (Edward's Syndrome)
-   Trisomy 13 (Patau's Syndrome)
-   Turner Syndrome
-   Klinefelter Syndrome
-   Triple X Syndrome

Organisms evolve across generations accoriding to cellular automata rules. All genomic data is programmatically generated, exported to CSV, cleaned and inserted into a structured SQLite database (3NF) for relational querying and analysis.

This project demonstrates: 
- Object-oriented programming
- MVC-style separation of simulation and rendering logic
- Stochastic modelling and probability simulation
- Custom hashing and collision detection
- Relational database design with foreign keys and joins
- ETL-style data transformation pipeline
- GUI-based simulation using Tkinter

