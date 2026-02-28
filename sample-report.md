# Resilience Scenario Studio Report

Generated at: `2026-02-28T09:02:41.595372+00:00`

## single-edge-partial_outage
- Priority: **P0**
- Score: **99.74**
- Blast radius: **4**
- Aggregate risk: **0.4386**

### Key Findings
- Blast radius hit 4 service(s).
- Aggregate risk index reached 0.4386.
- edge error-rate projected at 10.20%.
- api error-rate projected at 6.30%.
- db error-rate projected at 3.61%.

### Recommendations
- Add aggressive circuit breaking and load shedding for edge.
- Add aggressive circuit breaking and load shedding for api.
- Add aggressive circuit breaking and load shedding for db.
- Introduce dependency isolation cells to cap transitive failures.

## single-api-partial_outage
- Priority: **P0**
- Score: **100.0**
- Blast radius: **4**
- Aggregate risk: **0.4624**

### Key Findings
- Blast radius hit 4 service(s).
- Aggregate risk index reached 0.4624.
- api error-rate projected at 10.20%.
- db error-rate projected at 5.85%.
- payments error-rate projected at 5.44%.

### Recommendations
- Add aggressive circuit breaking and load shedding for api.
- Add aggressive circuit breaking and load shedding for db.
- Add aggressive circuit breaking and load shedding for payments.
- Introduce dependency isolation cells to cap transitive failures.

## single-auth-partial_outage
- Priority: **P1**
- Score: **50.73**
- Blast radius: **2**
- Aggregate risk: **0.2385**

### Key Findings
- Blast radius hit 2 service(s).
- Aggregate risk index reached 0.2385.
- auth error-rate projected at 10.20%.
- db error-rate projected at 5.70%.

### Recommendations
- Add aggressive circuit breaking and load shedding for auth.
- Add aggressive circuit breaking and load shedding for db.

## single-payments-partial_outage
- Priority: **P1**
- Score: **50.91**
- Blast radius: **2**
- Aggregate risk: **0.2425**

### Key Findings
- Blast radius hit 2 service(s).
- Aggregate risk index reached 0.2425.
- payments error-rate projected at 10.20%.
- db error-rate projected at 5.97%.

### Recommendations
- Add aggressive circuit breaking and load shedding for payments.
- Add aggressive circuit breaking and load shedding for db.

## single-db-partial_outage
- Priority: **P3**
- Score: **26.88**
- Blast radius: **1**
- Aggregate risk: **0.153**

### Key Findings
- Blast radius hit 1 service(s).
- Aggregate risk index reached 0.153.
- db error-rate projected at 10.20%.

### Recommendations
- Add aggressive circuit breaking and load shedding for db.

## cascade-edge-to-api
- Priority: **P0**
- Score: **100.0**
- Blast radius: **5**
- Aggregate risk: **0.4901**

### Key Findings
- Blast radius hit 5 service(s).
- Aggregate risk index reached 0.4901.
- edge error-rate projected at 11.40%.
- api error-rate projected at 7.04%.
- db error-rate projected at 4.04%.

### Recommendations
- Add aggressive circuit breaking and load shedding for edge.
- Add aggressive circuit breaking and load shedding for api.
- Add aggressive circuit breaking and load shedding for db.
- Introduce dependency isolation cells to cap transitive failures.

## cascade-payments-to-db
- Priority: **P1**
- Score: **51.56**
- Blast radius: **2**
- Aggregate risk: **0.2568**

### Key Findings
- Blast radius hit 2 service(s).
- Aggregate risk index reached 0.2568.
- payments error-rate projected at 10.80%.
- db error-rate projected at 6.32%.

### Recommendations
- Add aggressive circuit breaking and load shedding for payments.
- Add aggressive circuit breaking and load shedding for db.

## cascade-auth-to-db
- Priority: **P1**
- Score: **50.86**
- Blast radius: **2**
- Aggregate risk: **0.2414**

### Key Findings
- Blast radius hit 2 service(s).
- Aggregate risk index reached 0.2414.
- auth error-rate projected at 10.32%.
- db error-rate projected at 5.77%.

### Recommendations
- Add aggressive circuit breaking and load shedding for auth.
- Add aggressive circuit breaking and load shedding for db.
