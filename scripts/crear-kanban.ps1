# Crea las etiquetas y los issues del Kanban a partir de scripts/tareas-kanban.csv.
# Requisitos: GitHub CLI (gh) instalado y autenticado (gh auth login) con permisos sobre el repositorio.
# Uso (desde la raiz del repositorio):  pwsh scripts/crear-kanban.ps1 -Repo USUARIO/RayoLocal
# El tablero (GitHub Projects) se crea aparte; ver documentacion/bloque-1/kanban.md.
param([Parameter(Mandatory = $true)][string]$Repo)

foreach ($b in 1..4) { gh label create "bloque-$b" --repo $Repo --force | Out-Null }
gh label create "bloqueada" --repo $Repo --color B60205 --force | Out-Null

Import-Csv "$PSScriptRoot/tareas-kanban.csv" -Encoding UTF8 | ForEach-Object {
    $cuerpo = @"
**Descripción:** $($_.descripcion)

**Responsable:** sin asignar (la pareja debe acordarlo)

**Criterio de cierre:** $($_.criterio_cierre)

**Dependencias:** $($_.dependencias)

**Bloqueos:** ninguno registrado
"@
    gh issue create --repo $Repo --title "$($_.id) · $($_.titulo)" --body $cuerpo --label "bloque-$($_.bloque)"
}
