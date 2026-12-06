# Assignment short answers

1. **What is Docker?** Docker is a platform used to package and run applications in isolated containers.
2. **Difference between image and container:** An image is a read-only template; a container is a running instance of an image.
3. **What is Docker Compose?** A tool for defining and running multi-container applications using a YAML file.
4. **Why is WSL 2 used with Docker Desktop on Windows?** It provides a lightweight Linux environment required to run Linux containers efficiently.
5. **What is a Docker volume and why does PostgreSQL need one?** A volume stores data outside a container's writable layer so database data persists when containers are recreated.
6. **What is PostgreSQL?** PostgreSQL is an open-source relational database management system.
7. **Purpose of docker-compose.yml:** It defines services, images/build settings, ports, environment variables, networks, volumes and dependencies.
8. **Difference between docker compose up and down:** `up` creates/starts services; `down` stops and removes containers and networks (named volumes are kept unless `-v` is used).
9. **How does Python connect to PostgreSQL?** Through a database driver and connection URL; this project uses SQLAlchemy with psycopg.
10. **What are CRUD operations?** Create, Read, Update and Delete.
11. **What is a primary key?** A column (or set of columns) that uniquely identifies each row in a table.
12. **Why use parameterized SQL queries?** They separate data from SQL commands and help prevent SQL injection.
13. **What is requirements.txt?** A file listing Python packages and versions required by a project.
14. **What happens to volume data when a container is restarted?** It remains available because it is stored independently of the container.
15. **Difference between Git and GitHub:** Git is a version-control system; GitHub is an online platform for hosting and collaborating on Git repositories.
16. **What do git init, add, commit and push do?** `init` creates a local repository; `add` stages changes; `commit` records a snapshot; `push` uploads commits to a remote repository.
