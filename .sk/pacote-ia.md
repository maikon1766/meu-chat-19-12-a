# Pacote do projeto "meu-chat-19-12-A" para a IA
# 1 arquivos. Cada um começa com ===== ARQUIVO: caminho ===== e vem dentro de um bloco de código.

## Estrutura
```
├── css/
│   └── app.css
├── docs/
│   ├── cacabug.md
│   ├── laboratorio.md
│   ├── meuchat.md
│   ├── minisk.md
│   └── sk-juridico-html.md
├── icons/
│   ├── icon-192.png
│   └── icon-512.png
├── js/
│   ├── lib/
│   │   ├── cofre-arquivo.js
│   │   ├── ferramentas-lista.js
│   │   ├── ferramentas-montadas.js
│   │   ├── guia-maikon.js
│   │   ├── guia-versoes.js
│   │   ├── jszip.min.js
│   │   ├── kits-terminal.js
│   │   ├── nuvem-neon.js
│   │   ├── playground-replit.js
│   │   ├── reconhecer.js
│   │   ├── saldo-comum.js
│   │   ├── segredos.js
│   │   └── voz-conversa.js
│   ├── 00-base.js
│   ├── 10-banco.js
│   ├── 11-online.js
│   ├── 12-nuvem.js
│   ├── 13-aovivo.js
│   ├── 14-entrada.js
│   ├── 16-ver-nuvem.js
│   ├── 20-provedores.js
│   ├── 30-memoria.js
│   ├── 33-contextos.js
│   ├── 34-guia.js
│   ├── 35-jeito.js
│   ├── 36-gasto.js
│   ├── 37-arquivos.js
│   ├── 37-limpo.js
│   ├── 38-codigos.js
│   ├── 38-voz-conversa.js
│   ├── 39-qr.js
│   ├── 40-voz.js
│   ├── 41-pronto.js
│   ├── 42-testar.js
│   ├── 43-links.js
│   ├── 44-docs.js
│   ├── 45-mesa.js
│   ├── 50-internet.js
│   ├── 60-previa.js
│   ├── 70-texto.js
│   ├── 80-chat.js
│   ├── 85-config.js
│   ├── 86-ver-arquivo.js
│   ├── 87-cofre.js
│   ├── 88-repo-terminal.js
│   ├── 89-kits.js
│   ├── 90-backup.js
│   ├── 91-restaurar.js
│   ├── 95-ponte-lab.js
│   ├── 99-app.js
│   ├── janela-pc.js
│   └── nuvem-embutida.js
├── index.html
├── LEIA-ME.txt
├── manifest.json
├── README.md
├── sw.js
└── voz-francisco.py
```

===== ARQUIVO: manifest.json =====
```json
{
  "name": "Meu Chat",
  "short_name": "Meu Chat",
  "id": "meu-chat",
  "start_url": "./index.html",
  "scope": "./",
  "display": "standalone",
  "background_color": "#0f172a",
  "theme_color": "#0f172a",
  "lang": "pt-BR",
  "icons": [
    { "src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable" },
    { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }
  ]
}
```
===== FIM: manifest.json =====

