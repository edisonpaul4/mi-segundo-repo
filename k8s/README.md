# Chart de Helm

Instala o actualiza la aplicación en el namespace existente:

```sh
helm upgrade --install mi-segunda-app ./k8s --namespace vm-alumno-34
```

Si el namespace todavía no existe, agrega `--create-namespace`. Los valores
compartidos se configuran en `values.yaml`; por ejemplo, para usar otra imagen:

```sh
helm upgrade --install mi-segunda-app ./k8s --namespace vm-alumno-34 \
  --set-string image.tag=123
```

Si los recursos ya existen, Helm puede rechazar la instalación porque no son
propiedad de esta release. Revisa su propiedad y la estrategia de migración antes
de importarlos o reemplazarlos.

El HPA requiere Metrics Server y utiliza los porcentajes de CPU y memoria
respecto a las solicitudes de recursos del contenedor.
