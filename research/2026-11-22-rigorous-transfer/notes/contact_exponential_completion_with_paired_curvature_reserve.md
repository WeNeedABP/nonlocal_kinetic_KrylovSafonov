# Exact exponential completion with a paired-curvature reserve

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **EPC35**. Status: exact finite-mark algebra and scoped
diagnostic; independent audit requested. No communication inequality
or strict Gaussian Fisher reserve is claimed.

## 1. Actual source input and ancestry

Use DCC35, `communication_direct_capped_common_calendar_law.md`, exact
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, with its audit
`../audits/contact_audit_direct_capped_common_calendar_law.md`, exact
`971f57c4998fad5e06cdca9f182b39d5b36fb543`.
At a source of its actual common even row q in [a,b], a cap f obeys

    A f+delta J_f<=C,   A=Y+L_q,
    J_f=(1/2)int|delta_w^2 f|nu(dw),   delta>0.       (E1)

For g=exp(-beta f), beta>0, its exact chain rule gives

    A g>=-beta C g+beta delta g J_f+B_g,
    B_g=int[g'-g+beta g(f'-f)]q nu>=0.               (E2)

The pure exponential completion and the missing opposing-color mode
were already established by EXR35,
`challenge_exponential_height_opposing_gradient_reserve.md`, exact
`547b431c2e541c222dadbe87460b2e7190e91e4c` (the complete current file was read), and LX,
`research/2026-11-20-duality-regularisation/notes/challenge_logconvex_exponential_power_height.md`,
exact `05849fb276f73f7753f3a000b67ddba486132df4` (read in full).
EPC keeps the EXTRA DCC term in E2 rather than silently assigning a
strict reserve to the pure exponential.

## 2. One paired mark and the exact scalar minimization

Let phi be the actual positive weak test on the SOURCE phase, after
any observation has been backprojected. Fix one mark w. Put

    y_+=beta(f(z+w)-f(z)),  y_-=beta(f(z-w)-f(z)),
    u_+=phi(z+w)/phi(z),    u_-=phi(z-w)/phi(z),
    s=y_++y_-=beta delta_w^2 f(z),
    c=sqrt(u_+u_-),        eta=delta/q(z,w).          (E3)

Suppose 0<eta<1; a larger reserve can always be decreased to arrange
this. The paired physical weak-test current, the convex exponential
source B_g, and the retained curvature term in E2 give exactly, apart
from the separate -beta C g phi term,

    (q g phi/2)[exp(-y_+)u_++exp(-y_-)u_--2+s]
                                  +(delta g phi/2)|s|.           (E4)

This is obtained from the product rule
`A(g phi)=g Aphi+phi Ag+Gamma_q(g,phi)`; the sender tangent in B_g
cancels against beta Af. It is not a variation of the height separately
at each observation output.

At fixed s the arithmetic-geometric mean inequality gives

    exp(-y_+)u_++exp(-y_-)u_- >=2c exp(-s/2),         (E5)

with equality for a definite antisymmetric difference y_+-y_-.
Writing v=s/2, the remaining scalar minimum is

    inf_v [c exp(-v)-1+v+eta|v|]=H_eta(c),           (E6)

where

    H_eta(c)=
      -eta+(1-eta)log[c/(1-eta)],        0<c<1-eta,
      c-1,                             1-eta<=c<=1+eta,
      eta+(1+eta)log[c/(1+eta)],         c>1+eta.    (E7)

Indeed the derivative for v>0 is -c exp(-v)+1+eta, and for v<0 it
is -c exp(-v)+1-eta. If neither half-line contains a critical point,
the minimizer is v=0. Values and first derivatives match at the two
interfaces. Thus E4 is bounded below by

                         q g phi H_eta(c).         (E8)

Without the curvature reserve the exact minimum is q g phi log c.
Since E6 only adds a nonnegative term, H_eta(c)>=log c. The improvement
is real but acts on the symmetric log-height increment s. No bound on
the antisymmetric increment y_+-y_- follows from it.

For an actual Gaussian backprojected positive test, log-semiconvexity
gives c>=exp[-w^T L^T Gamma^{-1}Lw/2]. This may be used in E7 at the
SAME source. It does not convert H_eta into a positive relative Fisher
term without a further same-prior calculation.

## 3. The inactive global cap has a stronger separate sign

If f(z)=H is its global maximum, then g(z)=exp(-beta H) is its global
minimum and g(z+w)>=g(z) for every receiver. At interior calendar times
Yf(z)=Yg(z)=0. The exact physical contribution at this inactive source
therefore has the elementary lower bound

    (q/2)[g_+ phi_++g_- phi_--2g phi]
                         >=(q g/2)delta_w^2 phi.     (E9)

Using E2 and minimizing height ratios would discard part of this
information. In a capped complementary pair at least one source field
is inactive at every phase. Any future strict result must keep that
source partition and its actual observed conditional weights. The
inactive weight g can be exponentially small as H grows; E9 alone
does not assert a uniform color-Fisher fraction.

## 4. What the reserve does not control

Paired absolute curvature can vanish at a sender with nonzero velocity
gradient. For example in one velocity coordinate take

    f(v)=H_0+A sin(n v),   H_0>A>0.

At v=0, every paired increment is exactly zero, so J_f(0)=0 at every
stable order, while f'(0)=A n. This is the same basic odd-node mechanism
already used in `contact_stable_obstacle_subcritical_gradient_countertest.md`,
exact `3f932303ee0b723291bbabb13824ad7d1f8b85d9`; it is not a new
counterexample to the target.
One can flatten or extend this local profile while preserving its
odd-about-sender symmetry on the ranges being tested. A global cap
and a valid original source on an entire spacetime strip are additional
premises, not supplied by this snapshot.

In particular the DCC reserve cannot be treated as a pointwise bound
on the height gradient in the local exponential square completion.
At small marks, E7 has its minimizer s=0 whenever c is sufficiently
close to one. The antisymmetric height slope remains freely adjustable
in that algebraic comparison. This is consistent with EXR's zero
opposing-color reserve.

The exact candidate for a stronger estimate is E8 together with E9,
nonnegativity of the complete capped heights, their own-height law
budget, and the actual full receiving tails of the Gaussian weak test.
No one of these extra terms is replaced here by a generic snapshot
bound. The unrestricted horizontal/terminal communication obligation
remains open.

Provenance clarification: the predecessor
`499cce1fd63b8981914178cb15bd376c6d377240` is preserved byte-exactly at
`../versions/contact_paired_exponential_499cce1f.md`. The only change
above replaces an ambiguous reused acronym by its exact source path/hash.
