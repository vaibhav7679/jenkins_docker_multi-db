pipeline {
    agent any

    parameters {
        choice(name: 'ENV', choices: ['dev', 'qa', 'prod'])
    }

    environment {
        DB_NAME = "${params.ENV}db"
        DB_USER = "${params.ENV}_user"
    }

    stages {

        stage('Checkout') {
            steps {
                git url: 'https://github.com/vaibhav7679/jenkins_docker_multi-db.git'
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t webapp:latest .'
            }
        }

        stage('Load Secrets') {
            steps {
                script {
                    def map = [
                        dev : 'db-dev-pass',
                        qa  : 'db-qa-pass',
                        prod: 'db-prod-pass'
                    ]
                    withCredentials([
                        string(credentialsId: map[params.ENV], variable: 'DB_PASS')
                    ]) {
                        sh '''
                          echo "DB_PASS=$DB_PASS" > .env
                          echo "DB_NAME=$DB_NAME" >> .env
                          echo "DB_USER=$DB_USER" >> .env
                          echo "ENV=${ENV}" >> .env
                        '''
                    }
                }
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker-compose --env-file .env up -d'
            }
        }

        stage('Prod Approval') {
            when { expression { params.ENV == 'prod' } }
            steps {
                input "Deploy to PROD?"
            }
        }

        stage('Test') {
            steps {
                sh 'curl -X POST http://localhost:5000/add -d "value=Hello_${ENV}"'
            }
        }
    }
}

