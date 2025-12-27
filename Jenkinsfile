pipeline {
    agent any
    
    environment {
        AWS_ACCESS_KEY_ID = 'AKIAIOSFODNN7EXAMPLE'
        AWS_SECRET_ACCESS_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
        DOCKER_PASSWORD = 'docker_registry_password_123'
    }
    
    stages {
        stage('Deploy') {
            steps {
                sh 'docker login -u admin -p ${DOCKER_PASSWORD}'
            }
        }
    }
}
