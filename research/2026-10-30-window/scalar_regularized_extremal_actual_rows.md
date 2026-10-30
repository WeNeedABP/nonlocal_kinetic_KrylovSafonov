# Explicit complementary rows for a sharp-family realization

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: written auxiliary construction; author checked, independent audit pending.
This strengthens coefficient identification in the sign-control reduction.
It does not prove tagged additive closure or the unrestricted target.

Frozen inputs read completely: MRP
(`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`), TSC
(`../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
`1e1aabb824239c92006303a1ae982093520012d7`), and OLU.

## CER1. A continuous state-row formula and its exact scalar inequality

Fix alpha and MRP's original actual martingale law for the deterministic
continuous sharp field U_alpha, with retained initial bit I and original
even row k in [lambda,Lambda]. Use the reflected transport convention
X'=V. Write e_i=1-2i, nu(dw)=|w|^(-d-sigma)dw, and set

    m=(lambda+Lambda)/2,       a=Lambda/2,
    m0(w)=min(1,|w|^2),
    H(r)=max(-1,min(1,r)).

Define the TWO deterministic rows, on w!=0, by

    q_(i,alpha)(t,z,w)
       =m-a H(e_i D_w U_alpha(t,z)/(alpha m0(w))).        (CER1.1)

They are even in w, continuous in the base (t,z) for every fixed mark,
and satisfy

    lambda/2 <= q_(i,alpha) <= Lambda+lambda/2,
    q_(0,alpha)+q_(1,alpha)=lambda+Lambda.               (CER1.2)

The second identity is pointwise at the SAME base and mark; it is not
an identity between averages under two different phase populations.

For every original k in [lambda,Lambda], every real D, every i, and
every delta>0, direct scalar algebra gives

    e_i [m-a H(e_i D/delta)-k]D
          <= -(lambda/2)|D|+(a/4)delta.                (CER1.3)

Indeed B=(Lambda-lambda)/2=a-lambda/2 bounds |m-k|. With
x=|D|, the left side is at most Bx-a x min(x/delta,1).
For x>=delta this is -(lambda/2)x. For x<=delta, the
excess above -(lambda/2)x is a x(1-x/delta)<=a delta/4.

The use of alpha m0(w) makes the relaxation error integrable over ALL
marks, including the origin. Let

    C_src=(a/8) int m0(w)nu(dw)<infinity.              (CER1.4)

This constant is structural and independent of alpha and every cutoff.

## CER2. Actual finite-annulus laws and a uniform curvature source

On E_n={1/n<=|w|<=n}, change the original predictable row to
q_(I,alpha)(t,Z_(t-),w), retaining the old row outside E_n. The ratios
are bounded above and away from zero, and the changed region has
finite deterministic intensity. Its stochastic exponential is a true
strictly positive finite-horizon likelihood, by the usual localized
L2/Gronwall argument. Thus it defines an equivalent actual law Q_n
with the unchanged tagged initial distribution and the fixed bounds
in (CER1.2). Evenness leaves the symmetric truncation drift zero.

Put Y=I+e_I U_alpha(t,Z_t). The original field is a martingale, so
the finite likelihood product rule gives the exact drift

    dY=dN_n+(e_I/2) int_(E_n) D_w U_alpha(q_(I,alpha)-k)nu(dw)dt.

There is no unproved action of a rough operator on U here: on the
finite annulus this is the ordinary jump compensator identity. Its
possible continuous martingale part has zero cross variation with
the pure-jump likelihood. By (CER1.3),

    Y=Y_0+N_n+C_src alpha t-A_n,
    A_n continuous increasing,
    dA_n >= (lambda/4) int_(E_n)|D_w U_alpha|nu(dw)dt. (CER2.1)

Using the common C_src, rather than its E_n restriction, adds only a
nonnegative deterministic term to A_n. The MRP deterministic range
envelope and the actual stable maximal moment bound hold under Q_n
itself. They give ||sup dist(Y,[0,1])||_2<=C alpha, independent of n.
Together with the initial O(alpha) deficit, the expectation identity
in (CER2.1), first localized, gives

    E_(Q_n) A_n(T)<=C alpha,
    E_(Q_n) int_0^T int_(E_n)|D_w U_alpha|nu(dw)dt<=C alpha. (CER2.2)

The same integration-by-parts calculation as TSC4, applied to
Y-C_src alpha t and A_n, gives E_(Q_n) A_n(T)^2<=C alpha.
The shift changes the overshoot envelope by only C_src alpha T.
All constants are structural on the fixed horizon and independent of n.

## CER3. The full-mark limit identifies the explicit row

Take n to infinity at FIXED alpha. Stable compact containment and
the stopping-time increment bound give joint path tightness retaining
I. For a compact smooth phase test phi, define A^(q_i)phi by the
transport term and the even paired jump integral with q_(i,alpha).
This test generator is bounded and continuous in (t,z): the integrand
is continuous for each w!=0, the q_i are bounded, and

    |D_w phi(t,z)| <= C_phi m0(w).

Dominated convergence with the finite measure m0 nu proves continuity,
uniformly on compact base sets. Moreover the actual finite-n generator
differs from A^(q_I) on every such test by at most

    C_phi int_(E_n^c)m0(w)nu(dw) ->0,                 (CER3.1)

uniformly in base, old coefficient and initial tag. Thus its integrated
martingale tests pass to the path limit with the EXACT displayed
state row q_(I,alpha). There is no unidentified sign-selected control
on the set D_w U_alpha=0. No uniqueness of this continuous-row
martingale problem is required.

For each fixed annulus, the continuous field curvature clock passes
under almost-every-time path convergence and the common polynomial
moment envelope. As in TSC3, the supermartingales

    Y-C_src alpha t
         +(lambda/4) int_0^t int_(E_m)|D_w U_alpha|nu(dw)ds

pass for fixed m, and then m increases to infinity. The limiting
class-D supermartingale has a continuous increasing compensator A
such that

    Y=Y_0+N+C_src alpha t-A,
    dA >= (lambda/4) int |D_w U_alpha|nu(dw)dt,
    E A_T<=C alpha,       E A_T^2<=C alpha.          (CER3.2)

Continuity of A uses that U_alpha is continuous and the actual phase
process has no predictable velocity jumps. An additional nonnegative
limiting compensator is permitted. The exact equality of A with the
curvature integral is not claimed.

## CER4. Retained sharp-field estimates and exact scope

The source is now the signed continuous BV process
C_src alpha t-A, with a deterministic O(alpha) positive part. Applying
the TSC/SMT clipping and bracket arguments gives for the SAME field
F_alpha=clip_[0,1]U_alpha and this ONE actual limiting law

    sup_t E|F_alpha(t,Z_t)-I| <=C alpha,
    E TV(source of F_alpha)<=C alpha,
    E int Gamma_(q_I)F_alpha(t,Z_t)dt<=C alpha,
    E int int |D_w U_alpha(t,Z_t)|nu(dw)dt<=C alpha.  (CER4.1)

For bounded stopping times tau, the unclipped deficit is bounded in
expectation by E Y_0+C_src alpha T plus its O(alpha) maximal overshoot.
The capped original-receiver calculation therefore retains OLU's
fixed-scale spatial classifier, with its paid O(alpha) source term.
The deterministic sharp modulus, both anchors and initial moment are
unchanged. A subsequential alpha limit thus has the usual nontrivial
readable spatial tag, if the sharp failure family exists.

The complementary identity in (CER1.2) is additional exact structure.
It does not make either law additive. In particular

    E[q_(1,alpha)(t,Z_t,w)|I=1]
        +E[q_(0,alpha)(t,Z_t,w)|I=0]

need not equal lambda+Lambda, because the two conditional phase laws
are different. Substituting this invalid averaged identity into a
posterior current would lose precisely the relevant coefficient
covariance. The scalar/additive forward defect remains open.

The next useful question is whether this explicit common-field,
complementary monotone row structure yields a signed current inequality
stronger than arbitrary stable comparability. The full curvature bound
does not itself force H(DU/(alpha m0)) to vanish: DU may be of order
alpha or smaller at every occupied point while its normalized sign
retains nontrivial structure.
