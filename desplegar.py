#!/usr/bin/env python3
import subprocess

CARPETA = "manifiests"     # carpeta donde están los .yaml
MULTUS = "https://raw.githubusercontent.com/k8snetworkplumbingwg/multus-cni/master/deployments/multus-daemonset-thick.yml"


def ejecutar(comando):
    print(f"\n> {comando}")
    subprocess.run(comando, shell=True, check=True)     # si algo falla, se para aquí


# 1. Arrancar minikube
ejecutar("minikube start")

# 3. Permitir el tráfico entre pods por nuestros bridges (se pierde al reiniciar minikube)
ejecutar('minikube ssh -- "sudo iptables -I FORWARD -i br-+ -o br-+ -j ACCEPT"')
ejecutar('minikube ssh -- "sudo iptables -t nat -I POSTROUTING -o br-+ -j ACCEPT"')

# 4. Borrar lo que hubiera y desplegar la red
ejecutar(f"kubectl delete -f {CARPETA} --ignore-not-found --now")
ejecutar(f"kubectl apply -f {CARPETA}")

# 5. Esperar a los pods y mostrarlos
ejecutar("kubectl wait --for=condition=Ready pod --all --timeout=300s")
ejecutar("kubectl get pods")