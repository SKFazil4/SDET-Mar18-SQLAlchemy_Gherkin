from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine("mssql+pyodbc://ATMECSINLT-1507\\SQLEXPRESS/MyDatabase?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes")

Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(150), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)

    profile = relationship("Profile", back_populates='user', uselist=False)
    posts = relationship("Post", back_populates='user')

class Profile(Base):
    __tablename__ = 'profiles'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    bio = Column(String, nullable=True)

    user = relationship("User", back_populates='profile')

class Post(Base):
    __tablename__ = 'posts'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)

    user = relationship("User", back_populates="posts")
    post_tags = relationship("PostTag", back_populates="post")

class Tag(Base):
    __tablename__ = 'tags'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), unique=True, nullable=False)

    post_tags = relationship("PostTag", back_populates="tag")

class PostTag(Base):
    __tablename__ = 'post_tags'

    post_id = Column(Integer, ForeignKey("posts.id"), primary_key=True)
    tag_id = Column(Integer, ForeignKey("tags.id"), primary_key=True)

    post = relationship("Post", back_populates="post_tags")
    tag = relationship("Tag", back_populates="post_tags")

Base.metadata.create_all(engine)


# users_data = [
#     User(username="John", email="john@example.com", profile=Profile(bio="John is a Software Engineer")),
#     User(username="Doe", email="doe@example.com", profile=Profile(bio="Doe is a AI Engineer")),
#     User(username="Alice", email="alice@example.com", profile=Profile(bio="Alice is a ML Engineer")),
#     User(username="Chris", email="chris@example.com", profile=Profile(bio="Chris is a Data Engineer")),
#     User(username="Bob", email="bob@example.com", profile=Profile(bio="Bob is a Data Scientist")),
#     User(username="Nancy", email="nancy@example.com", profile=Profile(bio="Nancy is a Devops Engineer"))
# ]
#
# users_data = [
#     [
#         {
#             "title": "Clean Code Principles",
#             "content": "Writing maintainable and readable code is essential.",
#             "tags": ["Clean Code", "Best Practices", "Programming"]
#         },
#         {
#             "title": "Understanding REST APIs",
#             "content": "REST APIs are the backbone of modern web apps.",
#             "tags": ["API", "Backend", "Web Development"]
#         },
#         {
#             "title": "Design Patterns in Practice",
#             "content": "Using design patterns improves code scalability.",
#             "tags": ["Design Patterns", "OOP", "Architecture"]
#         },
#         {
#             "title": "Debugging Like a Pro",
#             "content": "Effective debugging saves hours of development time.",
#             "tags": ["Debugging", "Tools", "Programming"]
#         }
#     ],
#     [
#         {
#             "title": "Introduction to AI Models",
#             "content": "AI models are transforming industries.",
#             "tags": ["AI", "Models", "Technology"]
#         },
#         {
#             "title": "Neural Networks Explained",
#             "content": "Neural networks mimic the human brain.",
#             "tags": ["AI", "Neural Networks", "Deep Learning"]
#         },
#         {
#             "title": "AI in Real-World Applications",
#             "content": "AI is used in healthcare, finance, and more.",
#             "tags": ["AI", "Applications", "Innovation"]
#         },
#         {
#             "title": "Ethics in AI",
#             "content": "Responsible AI development is crucial.",
#             "tags": ["AI", "Ethics", "Policy"]
#         }
#     ],
#     [
#         {
#             "title": "Supervised vs Unsupervised Learning",
#             "content": "Understanding different ML approaches.",
#             "tags": ["ML", "Supervised Learning", "Unsupervised Learning"]
#         },
#         {
#             "title": "Feature Engineering Techniques",
#             "content": "Good features improve model performance.",
#             "tags": ["ML", "Feature Engineering", "Data"]
#         },
#         {
#             "title": "Model Evaluation Metrics",
#             "content": "Accuracy, precision, recall explained.",
#             "tags": ["ML", "Metrics", "Evaluation"]
#         },
#         {
#             "title": "Overfitting and Underfitting",
#             "content": "Balancing model complexity is key.",
#             "tags": ["ML", "Overfitting", "Modeling"]
#         }
#     ],
#     [
#         {
#             "title": "Building Data Pipelines",
#             "content": "Efficient pipelines ensure reliable data flow.",
#             "tags": ["Data Engineering", "ETL", "Pipelines"]
#         },
#         {
#             "title": "Introduction to Data Warehousing",
#             "content": "Data warehouses store structured data.",
#             "tags": ["Data Warehouse", "SQL", "Analytics"]
#         },
#         {
#             "title": "Batch vs Stream Processing",
#             "content": "Choosing the right data processing method.",
#             "tags": ["Streaming", "Batch Processing", "Big Data"]
#         },
#         {
#             "title": "Working with Big Data Tools",
#             "content": "Tools like Spark and Hadoop are essential.",
#             "tags": ["Big Data", "Spark", "Hadoop"]
#         }
#     ],
#     [
#         {
#             "title": "Data Cleaning Techniques",
#             "content": "Clean data leads to better insights.",
#             "tags": ["Data Science", "Data Cleaning", "Preprocessing"]
#         },
#         {
#             "title": "Exploratory Data Analysis",
#             "content": "EDA helps understand the dataset.",
#             "tags": ["EDA", "Visualization", "Data Science"]
#         },
#         {
#             "title": "Regression vs Classification",
#             "content": "Different problems need different models.",
#             "tags": ["ML", "Regression", "Classification"]
#         },
#         {
#             "title": "Data Visualization Tools",
#             "content": "Tools like Matplotlib and Seaborn.",
#             "tags": ["Visualization", "Python", "Data Science"]
#         }
#     ],
#     [
#         {
#             "title": "CI/CD Pipeline Basics",
#             "content": "Automating deployments improves efficiency.",
#             "tags": ["DevOps", "CI/CD", "Automation"]
#         },
#         {
#             "title": "Docker for Beginners",
#             "content": "Containerization simplifies deployment.",
#             "tags": ["Docker", "Containers", "DevOps"]
#         },
#         {
#             "title": "Kubernetes Orchestration",
#             "content": "Managing containers at scale.",
#             "tags": ["Kubernetes", "DevOps", "Cloud"]
#         },
#         {
#             "title": "Infrastructure as Code",
#             "content": "Managing infra using code tools like Terraform.",
#             "tags": ["IaC", "Terraform", "Cloud"]
#         }
#     ]
# ]
#
# for i in range(len(users_data)):
#     user_posts = users_data[i]
#
#     for j in user_posts:
#         post = Post(user_id = i+1, title = j["title"], content = j["content"])
#         session.add(post)
#         session.flush()  # get post.id
#
#         for k in j["tags"]:
#             tag = session.query(Tag).filter_by(name = k).first()
#             if not tag:
#                 tag = Tag(name=k)
#                 session.add(tag)
#                 session.flush()  # get tag.id
#
#             post_tag = PostTag(post_id=post.id, tag_id=tag.id)
#             session.add(post_tag)
#
# session.commit()
#
