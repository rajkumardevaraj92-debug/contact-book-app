pipeline {
    agent any

    stages {

        stage('Clone Code') {
            steps {
                git 'https://github.com/rajkumardevaraj92-debug/contact-app.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Backend') {
            steps {
                sh 'nohup python backend/app.py &'
            }
        }

        stage('Test API') {
            steps {
                sh 'curl http://localhost:5000/contacts'
            }
        }

        stage('Deploy Frontend') {
            steps {
                sh 'cp frontend/index.html /var/www/html/'
            }
        }
    }
}