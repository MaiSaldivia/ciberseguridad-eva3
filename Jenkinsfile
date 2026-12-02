pipeline {
    agent any

    stages {
        stage('1. Construcción (Build)') {
            steps {
                echo 'Construyendo imagen Docker de la aplicación web...'
                sh 'docker build -t securedev-app:latest .'
            }
        }

        stage('2. Pruebas Unitarias y Despliegue Temporal (Test)') {
            steps {
                echo 'Levantando contenedor para pruebas de integración y seguridad...'
                sh 'docker rm -f securedev-test || true'
                sh 'docker run -d --name securedev-test --network ciberseguridad-eva3_devsecops-net -p 5000:5000 securedev-app:latest'
                sh 'sleep 4'
                sh 'curl -f http://securedev-test:5000/health'
            }
        }

        stage('3. Pruebas Automatizadas de Seguridad (OWASP ZAP)') {
            steps {
                echo 'Ejecutando escaneo dinámico DAST con OWASP ZAP...'
                sh '''
                    docker rm -f zap-scanner || true
                    docker run --name zap-scanner --network ciberseguridad-eva3_devsecops-net \
                    ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                    -t "http://securedev-test:5000/?input=test" -m 1 -r reporte_zap.html || true
                    docker cp zap-scanner:/zap/wrk/reporte_zap.html ./reporte_zap.html || true
                    docker rm -f zap-scanner || true
                '''
            }
        }

        stage('4. Despliegue a Producción (Deploy)') {
            steps {
                echo 'Desplegando aplicación en entorno de producción...'
                sh 'docker rm -f securedev-test || true'
                sh 'docker rm -f securedev-prod || true'
                sh 'docker run -d --name securedev-prod --network ciberseguridad-eva3_devsecops-net -p 5000:5000 securedev-app:latest'
            }
        }
    }
    

    post {
        always {
            archiveArtifacts artifacts: 'reporte_zap.html', allowEmptyArchive: true
        }
    }
}