window.onload = function() {
  const esDocumentacionTaller = window.location.pathname.includes('/docs-taller');
  const archivoOpenAPI = esDocumentacionTaller
    ? '../swagger-taller.json'
    : '../swagger.json';

  window.ui = SwaggerUIBundle({
    url: archivoOpenAPI,
    dom_id: '#swagger-ui',
    deepLinking: true,
    presets: [
      SwaggerUIBundle.presets.apis,
      SwaggerUIStandalonePreset
    ],
    plugins: [
      SwaggerUIBundle.plugins.DownloadUrl
    ],
    layout: "StandaloneLayout"
  });
};
