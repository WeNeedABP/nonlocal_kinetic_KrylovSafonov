# Ground-parameter likelihoods and Bellman values are relatively Lipschitz

Date: 2026-11-15 UTC. Author: `/root/lag_flux`.
Abbreviation: **EGLP**, version 2.
Revision: adds the complementary-infimum estimate EGLP11a--d and its
linear native parameter payment. Version 1 remains preserved as blob
2234bdb645c57fc370e20abbbfcab8073a2eee5a; its audit is not reassigned.
Status: complete same-physical-state comparison; fresh audit requested.
It does not control a fixed-observation sheared score or sign the
remaining native logarithmic current.

This note was written through the GitHub connector after the execution
environment became unavailable at 22:23 UTC. Its exact source is retained
as a repository blob; no local-file write or local commit is asserted.

## 1. Exact laws, controls, and quantities being held fixed

Use the fixed native GSM/NLA stage, the original even row q, the
Student ground

    g(v)=c_g <v>^(-d-sigma),       g_e(v)=g(v+e),

and EGB's SAME bounded original control class. A control b is predictable,
tag-blind, even in its physical mark, and |b|<=kappa. It may initially
be restricted to any finite control annulus. In a comparison between
grounds it is the SAME predictable functional of the canonical
physical history; it is not differentiated with respect to e and is
not silently reoptimized within a fixed-law identity.

The original multiplier c=q+b has a structural positive lower bound
and a structural upper bound. All full receiving tails remain. The
actual controlled natural laws and their canonical drifts are those
already constructed and verified in NLA/NGB/EGB. The same comparison
also applies to FCL's positive physical cutoffs, replacing c by
1_(|w|>delta)c throughout. The estimate below is uniform in that cutoff
and in the control annulus.

The potential at a fixed physical path point is

    V_e^b(r,z)=L_(q+b)g_e(v)/g_e(v).                    (EGLP1)

When differentiating the parameter e, the physical time, phase z,
physical mark and realized canonical control history are held fixed.
No state, time, or mark derivative of q or b is taken.

The comparison is asserted for the existing actual laws just described.
It is not a new existence or uniqueness theorem for an arbitrary
state-measurable controlled jump equation.

## 2. Uniform parameter derivative of the frozen-row potential

There are structural constants C_g,C_V such that, for EVERY e in R^d,

    |grad_e log g(v+e)|<=C_g,
    |V_e^b(r,z)|+|grad_e V_e^b(r,z)|<=C_V.             (EGLP2)

The second assertion holds for every bounded even frozen physical
multiplier c(w), including the controlled and physically truncated
ones. Here is its full-mark proof.

For |w|<=1, pair w and -w before differentiating. The relative Student
derivative bounds through order three and comparability of g on unit
translations give

    |g(a+w)+g(a-w)-2g(a)|
       +|grad g(a+w)+grad g(a-w)-2grad g(a)|
                       <=C g(a)|w|^2,       a=v+e.

The complete small-mark integral is finite because sigma<2. For
|w|>1, the full relative Student convolution estimate gives

    int_(|w|>1)g(a+w)nu_sigma(dw)<=C g(a).

The same bound applies to |grad g| since |grad g|<=C g; the outgoing
terms have finite tail mass. These are uniform in a and in the frozen
bounded even multiplier. Thus |L_c g(a)|+|L_c grad g(a)|<=C g(a).
Differentiate the quotient in EGLP1 to obtain EGLP2. Dominated
differentiation is justified by precisely the paired small-mark and
full-tail bounds just displayed.

An even deletion or control-annulus indicator only restricts these
absolute paired/tail estimates. Therefore C_V does not depend on a
physical cutoff, control annulus, individual native coefficient
derivative, or on a bound for |e|. In particular

    |V_f^b(r,z)-V_e^b(r,z)|<=C_V |f-e|.              (EGLP3)

## 3. Exact whole-prefix density between two grounds

Fix a starting point (s,z_s) and a time horizon at most H. Set

    h_(f,e)(v)=g_f(v)/g_e(v).

The exact generator identity, including the natural canonical drift, is

    L_c^(g_e) h_(f,e) / h_(f,e)=V_f^b-V_e^b.         (EGLP4)

Indeed g_e h_(f,e)=g_f, and the ordinary ground-conjugation formula
gives this identity directly. The positive process

    D_t^(f|e,b)=h_(f,e)(V_t)/h_(f,e)(v_s)
        exp[-int_s^t (V_f^b-V_e^b)(r,Z_r)dr]          (EGLP5)

is the local likelihood martingale changing the actual g_e law into
the actual g_f law with the SAME original controlled multiplier.
Its jump ratios give c(r,Z,w)g_f(V+w)/g_f(V), and EGLP4 supplies the
correct compensator and canonical drift. Thus no untransformed-even
row is substituted for the natural one.

By the first bound in EGLP2,

    |log h_(f,e)(v)|<=C_g |f-e|

uniformly in every velocity. EGLP3 then gives the stronger bound

    |log D_t^(f|e,b)|<=C_H |f-e|,
    C_H=2C_g+H C_V.                                (EGLP6)

The bounded positive local martingale is therefore a true martingale.
This proves the whole-prefix change of law without any small-mark
likelihood-entropy comparison between unrelated rows.

For every nonnegative measurable functional A of the SAME physical
canonical path up to t,

    exp(-C_H|f-e|) E^(g_e,b) A
       <= E^(g_f,b) A
       <= exp(C_H|f-e|) E^(g_e,b) A.                 (EGLP7)

The functional must be held fixed in this statement. A parameter-
dependent observation or a changed physical starting point is not
covered merely by renaming it A. Copied predictable controls remain
legitimate by the same NGB verification argument as in EGB.

All displays hold for FCL's physically truncated laws as well, with
the corresponding truncated potentials and the SAME constant C_H.
The finite cutoff does not generate an additional drift term in EGLP4.

## 4. Relative Lipschitz Bellman values at the same physical state

Let Y_0=Y and Y_1=1-Y be EGB's fixed common future rewards. Their
time strip, spatial reward and canonical path functional do not depend
on e. Define the exact upper values

    P_i^e(s,z)=sup_(b in C_fin) E_(s,z)^(g_e,b) Y_i. (EGLP8)

Applying EGLP7 to each fixed control and then taking the two suprema
gives, for the SAME (s,z),

    exp(-C_H|f-e|) P_i^e(s,z)
       <=P_i^f(s,z)
       <=exp(C_H|f-e|) P_i^e(s,z).                  (EGLP9)

The optimizing controls need not coincide; they were never compared
inside one pathwise identity. The common control class and the
uniform fixed-control bound are what justify the supremum step.

For a fixed physical state, a coordinate P_i^e is either zero for
every e or strictly positive for every e. In the latter case

    |log P_i^f(s,z)-log P_i^e(s,z)|<=C_H |f-e|.     (EGLP10)

Thus its weak/a.e. parameter derivative satisfies
|grad_e P_i^e|<=C_H P_i^e. One may use the finite-difference inequality
EGLP9 instead of differentiating the value. No classical phase
derivative of the limiting Bellman envelope is required.

For the affine clipping p_i^e=eta+(1-2eta)P_i^e,
0<eta<=1/4, the same inequalities hold:

    exp(-C_H|f-e|)p_i^e<=p_i^f<=exp(C_H|f-e|)p_i^e. (EGLP11)

For example eta+k P_i^f<=eta+k exp(a)P_i^e
<=exp(a)(eta+k P_i^e), and the reverse bound is identical.
In particular the clipped logarithmic parameter constant is
independent of eta. The same statements hold for the own cutoff
values P_i^(e,delta), uniformly in delta.

### Complementary infima and the paid native parameter derivative

The same comparison also applies to the complementary lower value.
Before reward every law assigns the deterministic total reward weight
one, so

    1-P_i^e(s,z)=inf_(b in C_fin) E_(s,z)^(g_e,b)(1-Y_i).

The functional 1-Y_i is nonnegative and independent of the ground.
Taking infima in EGLP7 therefore gives

    exp(-C_H|f-e|)(1-P_i^e)
       <=1-P_i^f
       <=exp(C_H|f-e|)(1-P_i^e).                  (EGLP11a)

At a fixed physical state its zero set is again either all parameters
or none. Combining the weak/a.e. derivative bounds from EGLP9 and
EGLP11a yields the stronger estimate

    |grad_e P_i^e|<=C_H min(P_i^e,1-P_i^e),
    |grad_e p_i^e|<=C_H min(p_i^e-eta,1-eta-p_i^e). (EGLP11b)

This uses the infimum over the SAME control class; it does not assert
that the complement of an upper Bellman supermartingale is another
upper supermartingale.

For the two actual upper costs P_0^e+P_1^e>=1. Hence for either immutable
color I,

    min(P_i^e,1-P_i^e)<=P_I^e,       i=0,1,
    sum_i |grad_e p_i^e|<=2 C_H(1-2eta)P_I^e.      (EGLP11c)

The correct-coordinate derivative is thus also paid by the SMALL
own-bit cost. For any h_i in [eta,1-eta], in particular the actual
sheared harmonic vector, the part of the entropy derivative which
differentiates ONLY the native ground parameter satisfies

    |sum_i log(p_i^e/h_i) grad_e p_i^e|
                           <=2 C_H L_eta P_I^e.   (EGLP11d)

At a literal source this integrates to C L_eta d_delta. On its complete
actual cutoff future it integrates to C H L_eta d_delta by conditional
supermartingality of P_I^(e,delta). The analogous full-law statement
uses EGB's source cost. No physical cutoff rate occurs. Versions of
these parameter derivatives can be integrated against the actual joint
law: pulling the ground law back by EGLP12 leaves a positive weight
against a fixed original path law and Lebesgue e measure, so Fubini
retains the fixed-physical-state almost-everywhere derivatives.

EGLP11d controls ONLY the native-parameter part. Differentiating an
entire source-weighted entropy also differentiates W_t^e and the
sheared harmonic h_i; neither extra term is paid by EGLP11d.


This is stronger than coarse bounded-ground comparability, but is
still a SAME-PHYSICAL-STATE statement.

## 5. Literal source weights and the exact limit of this estimate

When an original source is first multiplied by
rho_e(v_s)=g_e(v_s)/g(v_s), its whole-prefix weight relative to the
original g-ground path law is

    W_t^e=rho_e(V_t)
          exp[-int_s^t(V_e^b-V_0^b)(r,Z_r)dr].       (EGLP12)

The initial ratio cancels exactly from EGLP5. Hence, on the SAME
realized original physical history,

    |grad_e log W_t^e|<=C_g+H C_V.                 (EGLP13)

This is a useful relative derivative of the actual source-descendant
weight. It is not a derivative of the law with a different physical
path held fixed. If an auxiliary density pi(e) is included, its own
derivative or cutoff boundary is additional. In particular the hard
factor 1_(|e|<=R) used in some existing notes has a boundary term in
any integration by parts and cannot be differentiated as though it
were a smooth positive density.

The limitation relevant to RBI/FCL is precise. At a FIXED observed
O=(Y,C), the original phase is

    z_e=(Y_x+(T-r)e,Y_v-e).

Changing e now also changes the physical state. The exact split is

    P_i^f(r,z_f)-P_i^e(r,z_e)
       =[P_i^f(r,z_f)-P_i^e(r,z_f)]
        +[P_i^e(r,z_f)-P_i^e(r,z_e)].              (EGLP14)

EGLP9 controls only the first bracket. The second contains a spatial
translation (T-r)(f-e) and a velocity translation -(f-e). No new
uniform phase modulus or spatial receiving estimate is proved here.

Likewise, in original physical coordinates the sheared harmonic
U(r,X-(T-r)e,V+e) changes along the direction
-(T-r)grad_x+grad_v as e varies. Its phase variation is not the
ground-parameter derivative in EGLP2. Changing e to e+w can exchange
a harmonic velocity receiver for a spatial increment (T-r)w; that
spatial increment remains unpaid.

Consequently EGLP does NOT bound RBI's sender rate-bias entropy,
identify an ordinary posterior with an incoming one, provide a
conditional observed-density derivative, or sign the sender
logarithmic current C_log. Any proposed auxiliary-e integration by
parts must retain EGLP14's phase term and all auxiliary boundaries.
The unrestricted target remains unresolved.

## Exact inputs and provenance

- EGB v1, `spatial_bounded_ground_bellman_comparison_and_linear_entropy_cost.md`,
  **a02cad54e21abbcb7efa8b671d65d4f724f5f842**: exact common control
  class, value identification and whole-prefix ground transformation.
- GSL v1, `spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`,
  **03a0b2b480ae49193e12665f8cb1baeb61fc7044**: frozen-row Student
  potential gradient and full receiving tail.
- NGB v2 **2c07b3240b5265ba83bfe59e03f373e114d57ef8** and NLA v2
  **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**: actual controlled
  native laws, verification and canonical natural drift.
- FCL v1 **c660ddcf041cbbd39a7383a1761c5e98a535857f**, fresh audit
  **540c85143c4e219538c165671a4916a602a68ec5**: physical cutoffs and
  their own actual Bellman values.
- RBI v1 **9cac6d765e5de16cb2f9417efbdce98757891357**, fresh audit
  **2727a3b357dce7adb04076ef04c279bf4dbd084e**: the retained
  same-sender rate-bias defect.

The relative parameter estimate was derived by `/root/lag_flux`;
`/root/spatial_trace` supplied the complementary-infimum strengthening
in EGLP11a--d, which the author reconstructed and integrated here.
`/root` requested this explicit scoped note after discussion of the
remaining logarithmic current. It is a new quantitative consequence
of the existing exact ground transform, not a new physical-law or
posterior substitution. Fixed window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
