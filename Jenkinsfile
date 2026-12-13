pipeline {
    agent any

    environment {
        SONAR_HOST_URL = 'http://54.227.159.214:9000'
    }

    tools {
        sonar 'sonar-scanner'
    }
    stages {
        stage('SonarQube Analysis') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'sonar-token',
                        variable: 'SONAR_TOKEN'
                    )
                ]) {
                    sh '''
                        venv/bin/pysonar \
                            -Dsonar.projectKey=pythonapp \
                            -Dsonar.projectName="Python Application" \
                            -Dsonar.projectVersion=1.0 \
                            -Dsonar.sources=src \
                            -Dsonar.sourceEncoding=UTF-8
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'SonarQube analysis completed successfully!'
        }

        failure {
            echo 'SonarQube analysis failed!'
        }
    }
}