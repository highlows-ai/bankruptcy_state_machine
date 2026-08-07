# Bankruptcy State Machine v1
_A mechanical, pressure‑based map of Chapter 11 as a state machine._

## Overview

This document models Chapter 11 as a **state machine** with:

- **States:** distinct pressure environments.
- **Transitions:** valves that move the system between states.
- **Pressure conditions:** liquidity, collateral, time, and behavioral stress.
- **Predator entry points:** where distressed investors and other actors gain leverage.

---

## State List

1. `PRE_DISTRESS`
2. `EARLY_DISTRESS`
3. `ACUTE_DISTRESS`
4. `FILING`
5. `DIP_FINANCING`
6. `SALE_363`
7. `PLAN_NEGOTIATION`
8. `EMERGENCE`

---

## State Definitions

### 1. `PRE_DISTRESS`

**Pressure conditions:**
- Liquidity stable; runway comfortable.
- Vendors cooperative; normal trade terms.
- Covenants loose; ample headroom.
- Collateral coverage intact.
- Sponsor optionality high.

**Predator entry points:**
- None active; only passive monitoring by credit/rating agencies.
- Distressed funds may watch leverage/margin trends but don’t act.

---

### 2. `EARLY_DISTRESS`

**Pressure conditions:**
- Liquidity runway compressing.
- Vendors begin tightening terms (shorter payment windows).
- Covenant headroom shrinking.
- Auditor language turns cautious.
- Sponsor behavior becomes reactive (cost cuts, “strategic review”).

**Predator entry points:**
- Trade creditors start pulling back.
- Unsecured lenders begin modeling recoveries.
- Distressed funds accumulate small, optional positions.
- Rating agencies issue outlook changes / initial downgrades.

---

### 3. `ACUTE_DISTRESS`

**Pressure conditions:**
- Liquidity cliff visible (weeks/months of cash).
- Covenant breach imminent or triggered.
- Collateral coverage deteriorating.
- Vendors demand COD or stop shipping.
- Sponsors scramble for refinancing / asset sales.

**Predator entry points:**
- Loan‑to‑own players accumulate junior secured / unsecured.
- Bond vultures buy deeply discounted paper.
- Private credit offers rescue financing with control terms.
- Ad‑hoc creditor groups begin forming.

---

### 4. `FILING` (Automatic Stay Triggered)

**Pressure conditions:**
- Liquidity effectively exhausted.
- No viable out‑of‑court solution.
- External enforcement pressure overwhelming.
- System enters court‑controlled environment.

**Mechanic:**
- **Automatic stay = freeze valve**:
  - Halts lawsuits, foreclosures, repossessions.
  - Centralizes all pressure inside the court process.
  - Judge becomes primary pressure regulator.

**Predator entry points:**
- DIP lenders propose structures.
- Secured creditors assert collateral rights.
- Unsecured creditors organize into official committees.
- Potential 363 buyers begin circling assets.

---

### 5. `DIP_FINANCING`

**Pressure conditions:**
- Liquidity temporarily restored via DIP.
- DIP lender gains superpriority over existing claims.
- Existing lenders face priming threat.
- Collateral stack re‑pressurized under new terms.

**Mechanic:**
- DIP is a **priming weapon**:
  - Reorders effective control in the stack.
  - Can force specific plan outcomes.
  - Often defines the new fulcrum.

**Predator entry points:**
- Hostile DIP lenders seize control (loan‑to‑own).
- Friendly DIP protects sponsors.
- Secured creditors negotiate protections / adequate protection.
- Unsecured creditors lose relative leverage.

---

### 6. `SALE_363`

**Pressure conditions:**
- Legacy liabilities targeted for wipe.
- Asset pressure relieved via sale.
- Stakeholder pressure redistributed around sale proceeds.
- Political / public pressure may spike (jobs, critical services).

**Mechanic:**
- **363 sale = reset valve**:
  - Transfers assets “free and clear” of many liabilities.
  - Converts operating pressure into allocation pressure (who gets proceeds).

**Predator entry points:**
- Strategic buyers acquire assets cleanly.
- PE sponsors buy assets without legacy obligations.
- Creditors credit‑bid collateral.
- Opportunistic buyers pick up assets at distressed prices.

---

### 7. `PLAN_NEGOTIATION`

**Pressure conditions:**
- Valuation disputes create localized pressure spikes.
- Time pressure increases (burn rate vs runway).
- Liquidity pressure returns as DIP runway shortens.
- Committee and inter‑creditor pressure intensifies.

**Mechanic:**
- Negotiation = **pressure + time + liquidity**:
  - Fulcrum creditors dictate terms.
  - Cramdown risk shapes behavior.
  - Each class’s leverage is a function of recovery vs alternatives.

**Predator entry points:**
- Fulcrum creditors design plan structure.
- Junior creditors attempt to climb the stack via litigation/negotiation.
- Sponsors try to retain equity via new money / rights offerings.
- Senior secured enforce control via collateral and plan veto power.

---

### 8. `EMERGENCE`

**Pressure conditions:**
- New capital structure stabilizes.
- Liquidity restored to sustainable levels.
- Vendor confidence returns.
- Ownership/control finalized (creditor‑owned, sponsor‑owned, or hybrid).

**Predator entry points:**
- Post‑emergence investors accumulate “NewCo” equity.
- Former creditors transition into owners.
- Sponsors may regain minority stakes or board roles.

---

## Transitions (High‑Level)

- `PRE_DISTRESS` → `EARLY_DISTRESS`  
  Trigger: margin compression, leverage increase, soft liquidity concerns.

- `EARLY_DISTRESS` → `ACUTE_DISTRESS`  
  Trigger: runway < threshold, covenant headroom nearly gone, vendor tightening.

- `ACUTE_DISTRESS` → `FILING`  
  Trigger: no viable refinancing, imminent default, board chooses Chapter 11.

- `FILING` → `DIP_FINANCING`  
  Trigger: court approval of DIP facility; liquidity restored under new control.

- `FILING` → `SALE_363`  
  Trigger: motion and approval for 363 sale; assets moved to buyer.

- `DIP_FINANCING` → `PLAN_NEGOTIATION`  
  Trigger: stabilized operations; focus shifts to capital structure resolution.

- `SALE_363` → `PLAN_NEGOTIATION`  
  Trigger: allocation of sale proceeds; plan needed to distribute value.

- `PLAN_NEGOTIATION` → `EMERGENCE`  
  Trigger: plan confirmation; new securities issued; old claims resolved.

---

## Operator Summary

- Bankruptcy is a **state machine** driven by:
  - Liquidity collapse (pressure shock),
  - Priority waterfall (pressure hierarchy),
  - Fulcrum formation (control layer),
  - Predator entry points (control actors).

- Each state is a **pressure chamber**; each transition is a **valve**.

This v1 is your reference map.  
Next step is v2: a **hydraulic diagram** or a **Python state machine** implementation in WSL.
