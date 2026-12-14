# Routing rubric and examples

Evaluate deliverable fit, essential workflow coverage, platform compatibility, and integration complexity. A strong match covers all mandatory stages without a new framework or coordination layer. A partial match has a specific gap; a single supplement is fine for a one-off feature. A new combination is warranted if independent required domains have shared state, repeated handoffs, or incompatible lifecycles that need a durable coordinator. Prefer the smallest effective route. Verify actual available tools separately from conceptual skill fit.

| Request | Route | Active specialists (examples) |
|---|---|---|
| Build a polished product analytics dashboard | Atelier | Kinetic, Pulse, Flux, Forma |
| Build an AI assistant with visible tool approvals and voice | Sentient | Nexus, Pilot, Vox, Echo, Bridge |
| Produce a cinematic narrated product trailer | Montage | Cinema, Frame, Vox, Echo |
| Build a playable 3D puzzle game | Forge | Arcade, Orbit, Sculpt, Pilot if needed |
| Make a talking desktop pet with emotions | Sprite | Hatch, Iris, Vox, Echo, Kinetic |
| Make a ChatGPT plugin with an interactive control panel | Craft | Foundry, Bridge, Pilot, Nexus |
| Convert a short animation to a GIF | Loop | Loop only |
| Build a reusable interactive math lesson platform with simulations, synchronized rendered lessons and assessments | Consider new composite only after checking current inventory | Axiom, Storyboard, Frame, Atelier-derived UI specialists, Pilot; specify assessment and content/render contracts |
| Design a game landing page with a short promotional video | Atelier + Montage for one-off; new composite only if repeated integrated workflow is required | Choose one UI runtime and one video pipeline |
| User asks an ordinary factual question | No skill routing needed | None |

For overlaps, prefer the existing application's animation engine; use Kinetic as design/physics guidance if it fits. Do not animate the same property with Flux and Tempo simultaneously. Use deterministic frame-based time for rendered video. Do not add a dependency merely because it appears in the parent composite. Treat source skills as references; validate current runtime APIs as needed. Keep user intent and actual host access authoritative.
