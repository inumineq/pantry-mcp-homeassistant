# Pantry til Home Assistant

Hold styr på køleskab, fryser og skabe fra Home Assistants sidemenu. Pantry kører på din egen
Home Assistant-server, og Home Assistant håndterer login.

Appen kræver Pantry MCP 0.2.0 eller nyere. Appens første version kan installeres, når Pantry MCP
0.2.0 er udgivet med et offentligt container-image.

1. Åbn appbutikken i Home Assistant, og vælg **Repositorier** i menuen.
2. Tilføj `https://github.com/inumineq/pantry-mcp-homeassistant`.
3. Installér **Pantry**, start appen, og vælg **Vis i sidemenu** eller **Åbn webgrænseflade**.

Data ligger i appens egen datamappe og er omfattet af Home Assistants backup af appen.
MCP og den installerbare webapp er tilgængelige med en [selvstændig Pantry-server](https://github.com/inumineq/pantry-mcp).
