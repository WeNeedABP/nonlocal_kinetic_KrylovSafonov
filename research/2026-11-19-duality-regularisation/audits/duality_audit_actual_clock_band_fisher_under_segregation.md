# Independent audit: actual-clock band Fisher under spatial segregation

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidate: `../notes/challenge_actual_clock_band_fisher_under_segregation.md`, frozen Git blob `1b70c4423dee1a631c938fa7a1dbc771107a183f`.

**Verdict: NO_GAP_FOUND in the conservative immutable-bit conditional scope C1–C9.** The proof yields a vanishing actual-noise Fisher budget on one natural lag band, assuming spatial segregation. It neither proves a positive lower bound for that budget nor excludes segregation. No source extension, terminal posterior substitution, or unrestricted regularity theorem is certified.

## 1. Inputs inspected in full

The candidate, projected rectangle `2e9a6c758a531cf68273799bb1c338f41026ac1b`, binary current `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`, and polynomial-observer current `7553bcb849a8ea7e2692c7c854558ac8c62280f9` were read completely. The underlying all-order existing-law sources were also fetched at the fixed initial repository head and read completely:

- `research/2026-10-30-second-window/clock_same_law_infinite_activity_lift.md`, blob `0ac7846692123919dd33a0fde7ac3a9e86608b18` (SLC).
- `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`, blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4` (SDR).
- `research/legacy-root/notes/2026-10-26/actual_graph_completed_clock_lift_20261026.md`, blob `9e69ce2157cc3677fbb8d8bc6279f5c324a11623` (GCL).

GCL alone is explicitly one dimensional and uses an earlier bridge. The all-dimensional, general predictable-row claims audited here use SLC and SDR instead. IPB is a provenance comparison, not a required uninspected input to this audit.

## 2. Original clock and incoming histories

SLC2 proves that the marked clock is Poisson relative to the complete causal own-history filtration, with deterministic intensity `dt nu(dq)`. Its future is independent of the whole past, including the immutable bit. SLC3 gives a causal conditional law after conditioning on the complete clock. Thus conditioning on that clock does not secretly tilt the initial distribution or import future row choices.

The precise insertion statement needed in C4 is SLC7:

    K(n+delta_(t,q),d history_<t,dw)
      =K(n,d history_<t) P_(t,history_<t,q)(dw).

It is an identity of kernels for `dt nu(dq) Pi(dn)` almost every insertion, proved with the actual compensator, causal conditioning and Mecke. In particular the strict pre-mark distribution on the right is the original one; this is stronger than just knowing the marginal intensity of the clock. The nonlinear Bayes risk is evaluated after this conditional-history mixture is formed, as required in C7. No linearization of the risk through Palm averaging occurs.

SDR6–7 attach a stationary Stein dilation bridge to each actual endpoint without changing any original path. The weighted parameter measure in SDR9 and endpoint Palm identity SDR10 remove the exceptional parameter/endpoint sets at every actual atom. The conditional one-time increment law within one atom is precisely an even, uniformly bounded Gaussian tilt at variance comparable to `q s`. Its incoming history and its tilt remain fixed as the fraction varies. This is the family used in C4, not a newly sampled bridge with a convenient row.

## 3. Characteristic derivative and Green identity

The future variance has the exact representation

    Hc(u,r)=c int_(u,U(t(u)+r))
                         (t(u)+r-t(v))^2 a(v)dv.

For `D=partial_u-b partial_r`, the target `t(u)+r` is constant. Hence `D Hc=-c a r^2`; this is valid distributionally through current-atom endpoints. The forecast `X+rV` has no transport derivative along the same characteristic. The cancellation happens before taking expectations, so it requires no initial velocity moment.

On a current atom of length q, `v=q s`. The remaining Gaussian covariance is `S_*+2c q(1-s)r^2 I`; the fixed Student kernel remains passive. In Q7 the choice `theta=2c`, followed by division by q, gives exactly

    (c/2) a r^2 F_x
       <=D Cbin+C_c a log(1+v r^2/ell_h^2)R/v.

Both the factor `c/2` and the anti-heat sign are correct. Integrating D over the rectangle gives

    int_h^(2h) [Cbin(U(T),r)-Cbin(0,r)]dr
      +int_0^T [Hbin(t,2h)-Hbin(t,h)]dt.

Thus C5 has the stated sign on its physical faces. The endpoint-strip bound `2 M(log 2)h` is safe (and slightly larger than necessary). The carrier on the second face is `b du=dt`, while the Fisher carrier remains `a du`.

At fixed h, `|D_y^j K_(ell_h)|<=C_j ell_h^(-j) K_(ell_h)` for j=1,2. After the exact characteristic cancellation, the convolved matrix generator therefore bounds the density derivative pointwise by `C a r^2 ell_h^(-2) p_i`. This gives a locally finite characteristic L1 derivative for every fixed clock, since its completed operational horizon is finite. Binary entropy regularization is legitimate: its derivative is controlled by the bounded binary entropy density, using the preceding relative derivative bounds. Equivalently one can work directly in the coordinate `t(u)+r`; the required boundary traces are supplied by narrow continuity and convolution. No separate estimate of the unbounded incoming-velocity current is required.

## 4. Physical faces and exact Palm error

Under `dt` the current clock atom has zero measure. The future Gaussian variance is at most `c r^2 S_(T+1)`, while `r V_t` tends to zero along every finite cadlag path. Student noise at width `ell_h` also tends to zero in probability. The argument uses the almost sure finiteness of the stable clock, not its nonexistent first moment.

A bounded continuous approximation to the Borel classifier in L2 of the original finite spatial occupation measure remains a valid classifier test after conditioning on the complete clock. Its error bounds the conditional Bayes risk, and boundedness plus convergence in probability passes this error back to the original spatial observation. This proves C6. The entropy estimate by a concave function of the risk then makes both physical entropy faces vanish, without any asserted convergence rate.

For the current error, put `r=h z` and `q=w ell_h^2/r^2=w h^(2/sigma)/z^2`. Since `alpha=sigma/2`,

    dr nu(dq)=c_nu z^sigma dz w^(-1-alpha)dw.

The fraction contributes exactly `log(1+w s) ds/s`. Its full positive measure, including both mark tails and both fraction endpoints, is finite by Q8. The risk is bounded by `M/4`.

For each fixed finite positive w, z and s, the inserted mark tends to zero. Its bridge innovation obeys `E|W|^2<=C q s`, and the current unspent observation variance is at most `C r^2 q=C ell_h^2 w`. The independent future clock contributes at most `C h^2 S_(T+1)`. Thus all new observation displacements tend to zero. SLC7 identifies the incoming `(t,X_t,I)` law with the original pre-mark law at every such insertion after averaging, so the same L2 classifier approximation error is available uniformly before the innovation. Dominated convergence against the finite transformed measure proves C9.

The insertion identities are almost-everywhere kernel identities, not assertions at each individually chosen deterministic mark. To formalize an arbitrary sequence `h_n` tending to zero, apply the changes of variables for each n and intersect the countably many full-measure sets before dominated convergence. This suffices for the displayed limit and avoids evaluating a conditional-law version on an unsupported pointwise diagonal.

## 5. Boundaries of the conclusion

The resulting vanishing integral has the literal weight `a(u) r^2 du dr`. An extra factor `1/r` would cost `1/h` and is not licensed. The bit remains conserved and the whole law is conservative; signed source actions would contain unbounded binary scores and are not covered by this proof. A positive communication/Fisher lower bound remains a distinct mathematical obligation. Within these boundaries the exact same-law, same-clock, and no-moment assertions in C1–C9 are justified.
