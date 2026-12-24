pipeline {
    agent any

    triggers {
        // Запуск за webhook від GitHub
        githubPush()
    }

    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Install') {
            steps {
                sh '''
                    rm -f report.xml devops-calculator.zip
                    python3 -m venv --clear .venv
                    .venv/bin/pip install -r requirements.txt ruff
                '''
            }
        }
        stage('Lint') {
            steps {
                sh '.venv/bin/ruff check .'
            }
        }
        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest -v --junitxml=report.xml'
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'report.xml'
                }
            }
        }
        stage('Package') {
            steps {
                sh 'git archive --format=zip -o devops-calculator.zip HEAD'
                archiveArtifacts artifacts: 'devops-calculator.zip', fingerprint: true
            }
        }
    }
}
