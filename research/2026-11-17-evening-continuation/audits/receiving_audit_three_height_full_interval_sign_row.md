# Independent audit of the three-height full-interval sign-row test

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Candidate: THI28 v1,
notes/material_three_height_full_interval_sign_row_test.md,
blob 72b2d6f8f7870d7d76a555e15165f5b5c9c6fdbf.
Verdict: **NO_GAP_FOUND at the stated full-stable, one-time SBR-selector scope.**

## Exact optimizer and material derivatives

The three threshold choices follow by comparing the decision slopes P-Q-R and P-R. The exact layer formula E=L_A Z1+Delta_A Z2 is correct, and differentiating the three heights gives Z1, Z1-Z2 and Z2 respectively. These are the actual KKT derivatives, including the dominant-source kink. The middle source derivative remains order one even though its local gap L_A is exponentially small.

For the single red profile a1+Delta_A chi(v/A), direct use of the paired stable generator gives the two material derivatives in THI5 with the stated factors. Their combination with the three KKT derivatives gives THI12 exactly. No factor two is missing.

The sign row is indeed qhi at the middle source's positive paired curvature, qlo at the far source's nonpositive curvature, and qlo on the constant blue slice. The zero-curvature convention is essential and correctly declared. Native drift signs are consistent with the genuine original comparison coefficient k=1.

## Full receiving ledger

For a red receiver between a1 and a2, the old loss is exactly L_A 1_(B0)+(u-a1)1_D. The constant blue loss is exactly L_A 1_(P<Q+R)+Delta_A 1_(P<R). These are the original decisions; no receiver optimization is substituted.

The bounded Gaussian second derivative controls arbitrary decision-set terms by C min(h^2,1). The blue/far half-space has distance of order A from each corresponding source. A split at a fixed multiple of A gives its full stable width estimate C A^(-sigma), with the small-mark derivative tail retained.

The red rise occurs only after 3A/4, whereas the blue/far likelihood boundary is asymptotically at A/2. Its old-decision receiving probability is therefore exponentially small on the entire rising region. This gives the stated full-tail bound. At the far red source, replacing a lower receiver by the maximum height a2 increases the loss and hence gives a valid upper bound on the physical current. The resulting physical bound THI11 includes every source and mark.

The fixed small qlo choice makes the compensating physical blue/far current smaller than the order-one KKT material debit. After that structural choice, taking A large proves the polynomial negative current while the risk is exponentially small.

## Embedding and scope

The affine transformation of every active height and decision threshold multiplies risk and current by delta0*tau, preserves curvature signs and puts the active heights in a prescribed fixed near-cap band. It preserves the opposite zero coordinate and the true old-decision losses. The two red sources use one actual red velocity profile on the same spatial slice, so there is no receiver incompatibility.

A phase/covariance rescaling retains the comparison with the physical width factor. It is correctly described as a current diagnostic and not as a verification of the original native initial law or sharp modulus.

The conclusion is specific to SBR's qlo at zero paired height curvature. An output-optimized row may increase the compensating blue current, so that different proposal is not ruled out by THI alone. FIO28 is a separate proposed construction designed to address that distinction; its validity is not used in this audit.

No repair is requested.
