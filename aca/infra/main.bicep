// Azure Container Apps — main Bicep for Agent Asset Manager
// Reads secrets from Key Vault; container image pulled from ACR via managed identity.

targetScope = 'resourceGroup'

@description('Short environment suffix, e.g. dev/prod')
param envName string
@description('Region for all resources')
param location string = resourceGroup().location
@description('Fully-qualified image ref')
param image string
@description('User-assigned managed identity resource ID')
param userAssignedIdentityId string
@description('Key Vault name holding GITHUB_TOKEN + DB creds')
param keyVaultName string
@description('Container Apps environment resource ID')
param caeId string

var appName = 'aam-${envName}'

resource app 'Microsoft.App/containerApps@2024-03-01' = {
  name: appName
  location: location
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userAssignedIdentityId}': {}
    }
  }
  properties: {
    managedEnvironmentId: caeId
    configuration: {
      ingress: {
        external: true
        targetPort: 8080
        transport: 'auto'
        traffic: [ { latestRevision: true, weight: 100 } ]
      }
      secrets: [
        { name: 'github-token', keyVaultUrl: 'https://${keyVaultName}.vault.azure.net/secrets/github-token', identity: userAssignedIdentityId }
        { name: 'db-password',  keyVaultUrl: 'https://${keyVaultName}.vault.azure.net/secrets/db-password',  identity: userAssignedIdentityId }
      ]
      registries: [
        { server: '${split(image, '/')[0]}', identity: userAssignedIdentityId }
      ]
    }
    template: {
      containers: [
        {
          name: 'app'
          image: image
          resources: { cpu: json('0.5'), memory: '1Gi' }
          env: [
            { name: 'GITHUB_TOKEN',                secretRef: 'github-token' }
            { name: 'SPRING_DATASOURCE_PASSWORD',  secretRef: 'db-password' }
            { name: 'MODELS_ENDPOINT',             value: 'https://models.github.ai/inference' }
            { name: 'MODELS_MODEL',                value: 'openai/gpt-5' }
          ]
          probes: [
            { type: 'Liveness',  httpGet: { path: '/actuator/health/liveness',  port: 8080 } }
            { type: 'Readiness', httpGet: { path: '/actuator/health/readiness', port: 8080 } }
          ]
        }
      ]
      scale: {
        minReplicas: 2
        maxReplicas: 20
        rules: [
          { name: 'http', http: { metadata: { concurrentRequests: '50' } } }
        ]
      }
    }
  }
}

output appFqdn string = app.properties.configuration.ingress.fqdn
