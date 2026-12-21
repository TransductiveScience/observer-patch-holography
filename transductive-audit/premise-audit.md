# Formal premise audit

Source baseline: 1930cf559db3e0256974f9c68b057c2a885f4143.
Source: Lean/ObserverPatchHolography/CoreAxioms.lean.
Status: source inspection; compilation and downstream dependency tracing pending.

CoreAxioms introduces typed hypotheses rather than global Lean axioms. The finite boundary checks concern a declared icosahedral template. They do not establish physical identification.

| Structure | Supplied property |
|---|---|
| BoundaryPacket | Isomorphism to declared boundary template |
| CarrierShadow | Readback, record, repair and checkpoint maps |
| MeaningNaturality | Commutation of interpretation and transport |
| FederationSupportShadow | Source-bound and degree-one bridge properties |
| InfoProjectionSpec | State-determining cover, feasible minimizer and uniqueness |

## OPH-02: identifiability

The field cover_state_determining assumes injectivity of the combined restrictions on feasible states. The field realized_unique assumes uniqueness of the feasible minimizer. Neither is established merely by defining the structure. Audit every constructor and downstream consumer before claiming circularity or a missing proof.

Test target: construct two distinct feasible states with identical accessible records, then identify which explicit hypothesis excludes them. Distinguish abstract restriction maps from physically available measurements.

The reference-law CHAIN.md reports classical alternatives fitting quantum records and multiple geometries fitting appointments. These are upstream reports, not independent reproductions.
