# Audit of the actual spatial occupation trace

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/potential_actual_spatial_occupation_trace_and_transport_gate.md`,
exact Git blob **d418cd5798f6a1f0a6691f8da88c389fc3e86a41** (SOT37).
Verdict: **NO_GAP_FOUND in the stated same-law upper-trace scope**.

The complete source was read. I reread PGC35, exact
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`, and its matching audit
`80b91d9b118cb35215c0cd1029a93376a3f517d7`; the complete DCC source
had been read earlier in this run, and its matching audit
`971f57c4998fad5e06cdca9f182b39d5b36fb543` was reread. I authored
NSC37's receiving inequality; that contribution is disclosed. This
review independently checks SOT's new spatial disintegration,
occupation and cutoff calculations. CBO is historical context, not
an input to the argument being checked here.

## 1. The own-height ledger and the receiving trace

With the genuine nonnegative buffer, T1 makes each own h_i a
nonnegative supermartingale up to the paid curvature and slack.
Full stopped Dynkin therefore gives T2 from its explicitly stated
own entrance bound. The initial value is not the wrong cap H.
The claimed supremum is a supremum of expectations, as required.

For T3, put u=v+w. Nonnegativity gives

    f(v+w)<=f(v+w)+f(v-w)
           =2f(v)+delta_w^2 f.

Integrate against psi_R(v+w)dw. For |v|<=R,
`sup_w psi_R(v+w)|w|^(d+sigma)<=C R^sigma`.
Replacing the signed second increment by its absolute value then
gives T3 with the full J_f and a harmless factor two absorbed in C.
Neither a velocity cutoff on receiving values nor a sign condition
on a pointwise first increment has been used.

T5 follows by integrating against the actual truncated source
measure, using the nonnegative original f_i and J_i. The optional
record interpretation is also legitimate: for |v|<=R a sufficiently
small fixed rate, of order a R^(-sigma), times psi_R(v+w)dw is
dominated by q(z,w)nu(dw). This thins physical jump records. It
does not assert that the extracted channel, or its future law, is
itself even or source-feasible.

## 2. The common spatial submeasure is the correct one

Disintegrate each actual velocity-truncated phase measure over
rho_i^R(t,dx), and then restrict its position marginal to
omega_t^R=rho_0^R(t) wedge rho_1^R(t). The resulting lifted source
measure is dominated by the original restricted phase measure.
Thus each nonnegative own-height and curvature integral remains
bounded by the corresponding original one.

At the common receiving point (t,x,u), the exact maximum-cap
property gives f_0+f_1>=H. The same Student probability is used for
both colors. Summing the two receiving inequalities proves T7;
ordinary time integration proves T8. There is no replacement of
space-time occupation by a geometric crossing time.

For completeness, the equivalence with space-time overlap follows
by taking the common dominating measure
`dt (rho_0^R(t)+rho_1^R(t))`. Its two Radon--Nikodym densities have
pointwise minimum equal to the density of `dt omega_t^R`. Thus the
time-disintegrated and space-time statements agree, including
singular spatial marginals.

## 3. Velocity tails and the rate in H

Let phi(v)=(1+|v|^2)^(p/2), 0<p<sigma<2. On increments smaller
than a fixed fraction of 1+|v|, its paired increment is bounded by
`C(1+|v|)^(p-2)|w|^2`. The integral of that bound is
`C(1+|v|)^(p-sigma)<=C`. The comparable-size annulus is bounded
by the same power using phi(v+/-w)<=C(1+|v|)^p. On the exterior,
the p-growth and p<sigma give that power again. This verifies the
uniform absolute stable increment bound used in T9.

The actual row upper bound b and localized Dynkin, followed by
Fatou, yield the p-moment estimate. The entrance moment and fixed
b are explicit constants; no velocity density is required.
Removing the positive tail submeasures can increase overlap by at
most their total removed mass. Consequently the error is bounded
by C S R^(-p). Balancing it with C R^sigma/H gives the stated
choice R=H^(1/(sigma+p)) and rate H^(-p/(sigma+p)).

This rate is correctly qualified at a fixed b. It cannot be used
uniformly if the actual row upper bound grows with H without an
additional constant calculation.

## 4. No transport or lower-overlap conclusion has been smuggled in

The result is an upper bound on actual spatial occupation overlap.
A lower trace T11 on that same law would contradict it. The source
does not infer such a lower trace from tightness, observation
overlap, or the receiving product measure.

T12 correctly identifies the obstruction to a free-flight use of
the receiver: the material derivative would be integrated under
a different transported measure. PGC pays it only on the actual
physical law unless a new comparison is proved. Keeping actual
future dynamics instead loses the product velocity distribution.
Both alternatives and their missing step are stated explicitly.

No correction is requested. The source proves a quantitative
finite-cap version of native spatial segregation, not positive
communication, a heat-kernel lower bound, or the main theorem.
