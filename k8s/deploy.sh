#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 || ! "$1" =~ ^[a-z0-9]([-a-z0-9]*[a-z0-9])?$ || ! "$2" =~ ^docker\.io/[a-z0-9][a-z0-9_-]*/mi-segunda-imagen:[a-zA-Z0-9_][a-zA-Z0-9_.-]*$ ]]; then
    printf 'Uso: bash k8s/deploy.sh PROYECTO docker.io/CUENTA/mi-segunda-imagen:ETIQUETA\n' >&2
    exit 2
fi

project=$1
image=$2
manifests=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)

account=$(oc whoami)
server=$(oc whoami --show-server)
printf 'Cuenta de OpenShift: %s\nServidor de OpenShift: %s\n' "$account" "$server"
oc get project "$project" -o name

deployment=$(oc set image --local -f "$manifests/deployment.yaml" "mi-segunda-app=$image" -o yaml)
oc -n "$project" apply -f "$manifests/configmap.yaml" -f "$manifests/service.yaml" -f - <<< "$deployment"
oc -n "$project" rollout status deployment/mi-segunda-app --timeout=5m
oc -n "$project" get deployment/mi-segunda-app service/mi-segunda-app
