# Bankruptcy State Machine — Mermaid Diagram (v3)

```mermaid
flowchart TD

    A[PRE_DISTRESS<br>Low Pressure] -->|Runway Compression| B[EARLY_DISTRESS<br>Rising Pressure]
    B -->|Liquidity Cliff| C[ACUTE_DISTRESS<br>Pressure Spike]
    C -->|Filing Decision| D[FILING<br>Freeze Valve]

    D -->|DIP Motion| E[DIP_FINANCING<br>Priming]
    D -->|363 Motion| F[SALE_363<br>Reset Valve]

    E --> G[PLAN_NEGOTIATION<br>Pressure Redistribution]
    F --> G

    G -->|Plan Confirmation| H[EMERGENCE<br>Pressure Normalized]
