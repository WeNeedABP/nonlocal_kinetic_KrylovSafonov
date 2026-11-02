# Independent audit of the actual-birth sharp characteristic modulus

Date: 2026-11-02. Auditor: /root/entropy_gate.
Source: trace_sharp_characteristic_birth_modulus.md, frozen Git blob
414c169a79d0e7d09cf4d7ed644e73a99ee2d142.
Verdict: NO_GAP_FOUND in BCM1--4 under their explicit global same-time
modulus and actual uniformly integrable profile-martingale assumptions.
This receipt does not prove the remaining source-fidelity comparison.

1. The conditional maximal estimate is valid at a bounded ACTUAL stopping
time with an arbitrary predictable even row. At a fixed radius R, the
large-jump compensator contributes C Lambda h R^(-sigma). On the event
with no such jump the remaining centered increment is a square-integrable
martingale with bracket bounded by C Lambda h R^(2-sigma). Symmetric
truncation removes the compensating drift, including when the split is
on either side of the canonical truncation radius. Conditional Doob and
the union bound give BCM2, and integration at q<sigma gives BCM3.

2. The kinetic position error is the time integral of the velocity
increment. Its beta/(1+sigma) moment contributes
h^(beta/(1+sigma)) h^(beta/[sigma(1+sigma)])=h^(beta/sigma),
exactly the same scaling as the velocity beta moment. The restriction
beta<1 permits the displayed subadditive metric-power estimate. No raw
velocity moment, critical stable moment, or independent physical noise
increment is introduced.

3. The free comparison value at tau+h is measurable in the stopped past.
Optional sampling of the ORIGINAL U martingale therefore gives its
conditional comparison with the true U at tau+h. Conditional Jensen
raises the fixed-beta moment constant to alpha/beta. This is the crucial
exp(C alpha) prefactor; an ordinary constant greater than one would not
pay FCM's sharp-alpha comparison. If desired one first restricts the
finite free comparison value to bounded stopped-past events; the same
estimate then removes that localization and pays its integrability.

4. The deterministic-h identities are first proved on {tau<=T-h}, an
event in the stopped past, using (tau+h) wedge T. A countable rational-h
intersection and continuity of U along its deterministic free line give
one probability-one all-h assertion at this stop. The further countable
intersection over genuine annular birth stops makes it valid on the
actual birth measure. This order justifies inserting the random later
birth time chosen by FCM's coupling. It does not invoke any universal
law from an unsupported phase point.

5. FCM's submeasures and conditional coupling preserve null birth
sets. Equal free output makes the two birth points lie on precisely one
free characteristic; the earlier birth is sufficient. Thus BCM5--6
use the original profile, retain the actual unnormalized source errors,
and introduce no fictitious free future. The lower coefficient
v_*^(-sigma) log v_* still tends to zero, so the note correctly leaves
the arbitrary O(alpha) fidelity constant unresolved.
