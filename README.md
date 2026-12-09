# mi-segundo-repo

La aplicación Python sirve en el puerto `8000`. Ejecuta `python -m unittest -v` para comprobar `/`, `/hola` y `/live`.

## Publicar la imagen en Docker Hub

En el fork, abre **Settings → Secrets and variables → Actions** y configura lo siguiente.

- Variable `DOCKERHUB_USERNAME` con tu usuario de Docker Hub.
- Secreto `DOCKERHUB_PAT` con un token de Docker Hub que tenga permiso de escritura.
- Variable opcional `DOCKERHUB_NAMESPACE` si publicas bajo una organización.

Activa GitHub Actions en el fork. El workflow **Build Docker image** se ejecuta al actualizar `main` o al iniciarlo manualmente desde **Actions**. Después de publicarla, el resumen de la ejecución muestra la referencia completa de la imagen y su etiqueta.

## Desplegar desde la VM del curso

En la VM, abre el repositorio e inicia sesión en el clúster con `oc` y tu cuenta del curso. Confirma el proyecto asignado con `oc projects`. Si la imagen es privada, configura primero un [pull secret de Docker Hub para la cuenta de servicio `default`](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/images/managing-images) en ese proyecto.

Ejecuta el script con el nombre del proyecto asignado y la referencia del resumen de GitHub Actions.

```bash
bash k8s/deploy.sh PROYECTO docker.io/CUENTA/mi-segunda-imagen:ETIQUETA
```

El script aplica los recursos al proyecto indicado y espera a que termine el rollout. Para probar el servicio, abre una terminal en la VM y ejecuta lo siguiente.

```bash
oc -n PROYECTO port-forward service/mi-segunda-app 8000:8000
```

En otra terminal de la VM, ejecuta `curl --fail http://127.0.0.1:8000/live`. La respuesta esperada es `ok`.
