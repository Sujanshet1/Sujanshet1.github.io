SUJAN SHET PORTFOLIO — deployment notes

GitHub Pages: upload the contents of this folder (not the folder itself) to the root of your Sujanshet1.github.io repository. In Settings > Pages select Deploy from a branch, main, /(root).
The portfolio was prepared with AI assistance; NEXUS and SENTINEL are AI-assisted prototypes. Review the source, test and extend them before presenting your own technical contributions. Review the résumé and its contact details before public deployment.

SUJAN SHET PORTFOLIO

Open index.html or serve the folder with `python -m http.server 8000`.
Deploy index.html and assets/ to a static host. The résumé PDF is included; review its contact information before publishing.
The NEXUS prototype is a new AI-assisted addition. Its browser demo uses real lexical BM25 retrieval and extractive answers, not a live LLM. Six illustrative technical notes are included. Added documents stay in memory and disappear on reload. No internet or API key needed. The previous Copilot interface remains a labeled reconstruction.

OPTIONAL LOCAL LLM EXPERIMENT
Install Ollama, start it, run `ollama pull qwen2.5:3b`, then `python nexus_local_llm.py`. The local service is independent of the static site. Example from another terminal:
curl -X POST http://127.0.0.1:8765/ask -H 'Content-Type: application/json' -d '{"question":"What is mesh convergence?","documents":[{"title":"Mesh note","text":"Mesh convergence is the process of refining a mesh until the quantity of interest changes acceptably little."}]}'
The server retrieves passages and requests a grounded response from a local model. Review model output and citations; it is not a validated engineering tool. Do not expose this development server to the public. The optional model generation was not tested against a running Ollama instance.

V6: Open nexus-demo.html for the dedicated lab. If JavaScript is unavailable, six expandable example answers are visible; live controls only appear after the retrieval engine initializes. For custom queries, use a full browser or static hosting.

V7: SENTINEL industrial fault classification prototype. Open sentinel-demo.html or the SENTINEL section. Preset scenario selection works with CSS alone; custom inference needs JavaScript. Run python train_sentinel.py to reproduce the model (standard library only). Synthetic data only; not validated on real machines. No live sensors, no API keys.
