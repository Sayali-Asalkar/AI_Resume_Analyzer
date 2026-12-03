
def generate_roadmap(missing_skills):
    """
    Generate a learning roadmap based on missing skills.
    """

    learning_resources = {
        "Python": {
            "topics": "Variables, Data Types, Loops, Functions, OOP",
            "practice": "Build a calculator using Python."
        },
        "Java": {
            "topics": "Basics, OOP, Inheritance, Exception Handling",
            "practice": "Build a student management program."
        },
        "SQL": {
            "topics": "Queries, Joins, Group By, Subqueries",
            "practice": "Create and query a student database."
        },
        "Excel": {
            "topics": "Formulas, Functions, Charts, Pivot Tables",
            "practice": "Create a student performance report."
        },
        "Pandas": {
            "topics": "Series, DataFrames, Data Cleaning, Data Analysis",
            "practice": "Analyze a CSV dataset using Pandas."
        },
        "Power BI": {
            "topics": "Data Import, Data Modeling, DAX, Visualization",
            "practice": "Create an interactive sales dashboard."
        },
        "Machine Learning": {
            "topics": "Regression, Classification, Clustering, Model Evaluation",
            "practice": "Build a simple prediction model."
        },
        "Scikit-learn": {
            "topics": "Preprocessing, Training, Prediction, Model Evaluation",
            "practice": "Build a classification model."
        },
        "Deep Learning": {
            "topics": "Neural Networks, Backpropagation, CNN, RNN",
            "practice": "Build a basic neural network."
        },
        "LLM": {
            "topics": "Large Language Models, Prompt Engineering, Tokens",
            "practice": "Build a simple LLM-based application."
        },
        "RAG": {
            "topics": "Embeddings, Vector Databases, Retrieval, Generation",
            "practice": "Build a document question-answering system."
        },
        "APIs": {
            "topics": "HTTP Methods, REST APIs, JSON, API Requests",
            "practice": "Create a simple REST API."
        },
        "NLP": {
            "topics": "Text Processing, Tokenization, Stemming, Sentiment Analysis",
            "practice": "Build a basic text classification system."
        },
        "Transformers": {
            "topics": "Attention, Encoder, Decoder, Transformer Architecture",
            "practice": "Use a pretrained transformer model."
        },
        "Hugging Face": {
            "topics": "Transformers Library, Pipelines, Tokenizers, Models",
            "practice": "Create a text classification application."
        },
        "OpenCV": {
            "topics": "Image Processing, Filtering, Edge Detection, Contours",
            "practice": "Build a basic image processing application."
        },
        "CNN": {
            "topics": "Convolution, Pooling, Filters, Image Classification",
            "practice": "Build an image classification model."
        },
        "YOLO": {
            "topics": "Object Detection, Bounding Boxes, Model Training",
            "practice": "Build a simple object detection application."
        },
        "Docker": {
            "topics": "Images, Containers, Dockerfile, Docker Compose",
            "practice": "Containerize a Python application."
        },
        "FastAPI": {
            "topics": "Routes, HTTP Methods, Request, Response, Pydantic",
            "practice": "Build a Python REST API using FastAPI."
        },
        "Git": {
            "topics": "Repositories, Commits, Branches, Merge, GitHub",
            "practice": "Upload a project to GitHub."
        },
        "AWS": {
            "topics": "EC2, S3, IAM, Cloud Computing",
            "practice": "Deploy a basic application on AWS."
        },
        "Microsoft Azure": {
            "topics": "Azure Services, Virtual Machines, Storage, SQL Azure",
            "practice": "Explore and deploy a basic Azure application."
        },
        "Google Cloud": {
            "topics": "Compute Engine, Cloud Storage, IAM",
            "practice": "Deploy a basic application on Google Cloud."
        }
    }

    roadmap = []

    for skill in missing_skills:
        if skill in learning_resources:
            roadmap.append({
                "skill": skill,
                "topics": learning_resources[skill]["topics"],
                "practice": learning_resources[skill]["practice"]
            })
        else:
            roadmap.append({
                "skill": skill,
                "topics": "Learn the fundamentals and practical applications",
                "practice": "Complete a beginner-level project."
            })

    return roadmap
