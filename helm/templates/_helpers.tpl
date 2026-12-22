{{- define "app.name" -}}
{{- .Values.nameOverride | default .Chart.Name | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "app.fullname" -}}
{{- $name := include "app.name" . }}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}

{{/* Name of a component's resources. Takes (dict "root" . "component" "backend"). */}}
{{- define "app.componentFullname" -}}
{{- printf "%s-%s" (include "app.fullname" .root | trunc 54 | trimSuffix "-") .component }}
{{- end }}

{{- define "app.selectorLabels" -}}
app.kubernetes.io/name: {{ include "app.name" .root }}
app.kubernetes.io/instance: {{ .root.Release.Name }}
app.kubernetes.io/component: {{ .component }}
{{- end }}

{{- define "app.labels" -}}
{{ include "app.selectorLabels" . }}
app.kubernetes.io/version: {{ .root.Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .root.Release.Service }}
helm.sh/chart: {{ printf "%s-%s" .root.Chart.Name .root.Chart.Version | replace "+" "_" }}
{{- end }}

{{- define "app.secretName" -}}
{{- .Values.secrets.existingSecret | default (include "app.componentFullname" (dict "root" . "component" "backend")) }}
{{- end }}

{{/* Environment shared by the backend and by its migrations. */}}
{{- define "app.backendEnv" -}}
{{- $publicUrl := .Values.publicUrl | trimSuffix "/" }}
- name: BACKEND_PUBLIC_URL
  value: {{ $publicUrl | quote }}
- name: FRONTEND_URL
  value: {{ $publicUrl | quote }}
- name: SESSION_COOKIE_SECURE
  value: {{ hasPrefix "https://" $publicUrl | quote }}
- name: OIDC_ISSUER
  value: {{ .Values.oidc.issuer | quote }}
- name: OIDC_DISCOVERY_URL
  value: {{ .Values.oidc.discoveryUrl | quote }}
- name: OIDC_CLIENT_ID
  value: {{ .Values.oidc.clientId | quote }}
- name: OIDC_ROLES_CLAIM
  value: {{ .Values.oidc.rolesClaim | quote }}
- name: OIDC_ADMIN_ROLE
  value: {{ .Values.oidc.adminRole | quote }}
- name: AWS_BUCKET
  value: {{ .Values.s3.bucket | quote }}
- name: AWS_REGION
  value: {{ .Values.s3.region | quote }}
{{- if .Values.postgres.enabled }}
- name: DATABASE_PASSWORD
  valueFrom:
    secretKeyRef:
      name: {{ include "postgres.fullname" .Subcharts.postgres }}
      key: postgres-password
- name: DATABASE_URL
  value: "postgresql+asyncpg://postgres:$(DATABASE_PASSWORD)@{{ include "postgres.fullname" .Subcharts.postgres }}:5432/{{ .Values.postgres.auth.database }}"
{{- end }}
{{- if .Values.rustfs.enabled }}
- name: AWS_ENDPOINT_URL
  value: "http://{{ include "rustfs.fullname" .Subcharts.rustfs }}:9000"
- name: AWS_ACCESS_KEY_ID
  valueFrom:
    secretKeyRef:
      name: {{ include "rustfs.fullname" .Subcharts.rustfs }}
      key: access-key
- name: AWS_SECRET_ACCESS_KEY
  valueFrom:
    secretKeyRef:
      name: {{ include "rustfs.fullname" .Subcharts.rustfs }}
      key: secret-key
{{- else }}
- name: AWS_ENDPOINT_URL
  value: {{ required "externalS3.endpointUrl is required when rustfs is disabled" .Values.externalS3.endpointUrl | quote }}
{{- end }}
{{- range $name, $value := .Values.backend.env }}
- name: {{ $name }}
  value: {{ $value | quote }}
{{- end }}
{{- end }}
