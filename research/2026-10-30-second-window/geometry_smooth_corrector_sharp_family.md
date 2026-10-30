# Fixed smooth correctors preserve the common sharp family

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved extension of NCF, with constants depending explicitly on
one fixed smooth corrector. This supplies admissible corrected families;
it does not solve the finite-probe dual feasibility problem in FCD.

Frozen dependency: NCF,
`../2026-10-30-window/current_common_state_narrow_cap_field.md`, Git blob
`4590b4f1ea7698d90135d2d112aff62c77958577`. Its full actual-law construction,
source/curvature passage and sharp-family hypotheses are retained. Also use
MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25`: U_alpha is a CONTINUOUS
ancient viscosity profile, realized as a true martingale on one original
actual law. No differentiability or pointwise original-row equation for
U_alpha is assumed in this note.

## SCF1. Corrector hypotheses and exact anchors

Let g be fixed, bounded, smooth in (t,x,v), with bounded kinetic generator
on every finite horizon uniformly for rows in the original interval:

    a_g(t)=sup_(z,lambda<=k<=Lambda) |A^k g(t,z)|,
    integral_0^T a_g(t)dt<infinity for every finite T.

Here A^k=partial_t+v.grad_x+L_k in the reflected forward convention.
For example a smooth compactly supported phase-time probe has these
properties. Also assume a finite global kinetic Holder bound at one
fixed positive exponent theta. Compact smooth probes have such a bound
on the relevant time domain with any sufficiently small
0<theta<=min(1,sigma). Take alpha<=theta.

Let p0,p1 be the original exact anchor points, U_alpha(p0)=0 and
U_alpha(p1)=1. Put

    b_alpha=1-alpha[g(p1)-g(p0)],
    U_alpha^g=[U_alpha-alpha g+alpha g(p0)]/b_alpha.

For alpha small enough depending only on ||g||_infinity, b_alpha lies
in [1/2,3/2]. The corrected field fixes BOTH original anchors exactly.
It has the same initial tagged law, with

    E|U_alpha^g(0,Z0)-I|<=C_g alpha.

Its range overshoot is bounded by b_alpha^(-1) times the old overshoot
plus C_g alpha. Its global growth envelope is at most 1+C_g alpha times
the old ancient envelope plus a bounded O(C_g alpha) correction. Its
sharp modulus is

    |U_alpha^g(p)-U_alpha^g(p')|
                         <=(1+C_g alpha)d_k(p,p')^alpha. (SCF1)

For d_k<=1 use the theta-Holder bound and alpha<=theta; for d_k>=1 use
boundedness of g. The affine normalization contributes another
1+C_g alpha factor. Thus the precise sharp exponent is retained.

The exact ORIGINAL-LAW statement is a semimartingale identity. Let
M^U_t=U_alpha(t,Z_t) be MRP's martingale, let k_t be its original
predictable row, and apply the ordinary smooth-field Ito formula only
to g:

    d g(t,Z_t)=dM^g_t+A^(k_t)g(t,Z_t)dt.

Then

    d U_alpha^g(t,Z_t)
       =b_alpha^(-1)dM^U_t-(alpha/b_alpha)dM^g_t
                    -(alpha/b_alpha)A^(k_t)g(t,Z_t)dt.  (SCF2)

Thus its original-law drift has absolute value at most
`2 alpha a_g(t)`. This is not a pointwise equation obtained by applying
a generator to the merely continuous U_alpha. The original M^U may have
a continuous martingale part even though physical V has none. The
smooth corrector's martingale part is purely discontinuous; the possible
continuous part of M^U is retained throughout.

## SCF2. One common state row and two paid caps

Apply NCF's formula to U_alpha^g, with exactly the same

    kappa=1/2-alpha,
    gamma_g=1-2 clip_[0,1](U_alpha^g),
    m=(lambda+Lambda)/2, a=Lambda/2,
    delta=alpha^2(1+t)^(-1)min(1,|w|^2).

The selected row is

    q_alpha^g=m-a H(gamma_g D_w U_alpha^g/delta).

It is independent of I, continuous in the state for each nonzero mark,
increment even, and lies in the SAME fixed structural interval
[lambda/2,Lambda+lambda/2]. No corrector norm enters these row bounds.

Define C_i^g=min(i+(1-2i)U_alpha^g,kappa) and form the repaired field
G_alpha^g from their normalized difference as in NCF1.3. NCF3.2 applies
without change to the row-change contribution involving D_w U_alpha^g.
The additional original-law drift in SCF2 has absolute value at most
2 alpha a_g(t). Therefore both cap decompositions can use the SAME
increasing deterministic source

    s_alpha^g(t)=c_* alpha log(1+t)
                              +2 alpha integral_0^t a_g(r)dr,
    C_i^g(t)=C_i^g(0)+N_i^g(t)+s_alpha^g(t)-A_i^g(t),

where A_i^g is continuous predictable increasing. Concavity corrections
are retained with their favorable sign, exactly as in NCF3--4.
Moreover

    d(A_0^g+A_1^g)
       >=(lambda*kappa/2) integral |D_w G_alpha^g|nu(dw)dt. (SCF3)

The deterministic forcing is paid before this lower bound is extracted;
it is not being assigned an unproved favorable sign.

## SCF3. All sharp budgets remain O(alpha) for fixed g

The cap-sum endpoint identity NCF5.1 is purely scalar and applies to
U_alpha^g. Its initial excess and maximal overshoot are O(C_g alpha).
Adding the cap decompositions consequently gives, on each fixed
physical horizon T,

    E(A_0^g(T)+A_1^g(T))<=C_(g,T) alpha,
    E(A_0^g(T)+A_1^g(T))^2<=C_(g,T)(alpha+alpha^2).

The second assertion is the same integration-by-parts argument as
NCF5.3, with s_alpha replaced by s_alpha^g and the paid corrected
overshoot. Constants depend on the displayed corrector norms and on
integral_0^T a_g, not on any finite-annulus likelihood norm.

Subtracting the two cap identities cancels s_alpha^g exactly. Therefore
G_alpha^g has a common BV source of expected variation O(C_(g,T) alpha),
its full absolute second-difference curvature has that same order by
SCF3, and NCF's clipped-deficit/energy argument gives

    sup_(tau<=T) E|clip(G_alpha^g)(tau,Z_tau)-I|
       +E TV(source of clip(G_alpha^g);[0,T])
       +E integral_0^T Gamma_(q_alpha^g)clip(G_alpha^g)dt
                                      <=C_(g,T) alpha. (SCF4)

The supremum is over bounded stopping times. The repaired field still
has its two exact anchors and a sharp modulus 1+C_g alpha.

## SCF4. Actual-law construction and scope

Start from the same MRP actual law used by NCF. The corrected field has
the exact semimartingale identity SCF2 on that law. Change the row only
on a finite even annulus E_n by its finite positive likelihood. The
likelihood is purely discontinuous, so it has zero covariation with
M^U's possible continuous martingale part. The added predictable drift
is exactly

    (1/2)integral_(E_n)(q_alpha^g-k_t)D_w U_alpha^g nu(dw)dt.

This uses the actual jumps of the continuous field along the physical
path, not an Ito formula differentiating U_alpha. The preceding cap
estimates therefore hold on each changed actual law. Any continuous
martingale concavity correction is retained with its favorable sign.
All estimates are paid by that changed law's own stable moment envelope
and corrected deterministic range.

The generator of q_alpha^g on a compact SMOOTH TEST is continuous in
the state, by the same dominated convergence argument as NCF6. Its
omitted-annulus error is controlled by that test's centered second
differences and the structural row bound; no derivative of U_alpha
is used in this generator passage. Exhaust
the annuli, retain the initial tagged law, and use that existing
compactness/predictable-decomposition argument. It identifies the exact
common row q_alpha^g and passes SCF3--4. No new uniqueness theorem or
Markov selection is introduced. Fixed-horizon constructions may be
joined by NCF's existing diagonal method when the stated corrector
bounds hold on every finite horizon.

Thus every FIXED admissible g produces another legitimate common sharp
family, with the same structural row bounds and exact anchors. OLU can
be applied with constants depending on g. What has not been proved is
that g can be chosen to make specified scalar-forward defects vanish,
that a dual optimizer stays bounded as alpha decreases, or that the
OLU constants stay uniform over a growing family of correctors. Those
are the distinct obligations in geometry_finite_probe_corrector_duality.md.
