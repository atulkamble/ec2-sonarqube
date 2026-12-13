pipeline {
    agent any

    environment {
        SONAR_HOST_URL = 'http://54.227.159.214:9000'
    }

    stages {
        stage('Install PySonar') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install pysonar
                '''
            }
        }

        stage('SonarQube Analysis') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'sonar-token',
                        variable: 'SONAR_TOKEN'
                    )
                ]) {
                    sh '''
                        sources=.
                        if [ -d src ]; then sources=src; fi
                        .venv/bin/pysonar \\
                            -Dsonar.projectKey=pythonapp \\
                            -Dsonar.projectName="Python Application" \\
                            -Dsonar.projectVersion=1.0 \\
                            -Dsonar.sources="$sources" \\
                            '-Dsonar.exclusions=.venv/**,venv/**' \\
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