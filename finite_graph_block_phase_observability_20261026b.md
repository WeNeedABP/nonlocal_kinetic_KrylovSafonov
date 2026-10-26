# Two finite graph-clock noise blocks give quantitative phase observability

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: complete auxiliary finite-block theorem; independent audit requested.
The parent posed this explicit probe. There are NO extra small-noise
intervals in the model below. Restoring the actual full small clock is a
separate obligation and is not treated as a perturbation without proof.

## FBO1. One odd bi-Lipschitz Brownian map has a uniform Gaussian envelope

Let 0<ell<=L<infinity. For each hidden prestate z, let T_z:R->R be odd,
increasing, jointly Borel, and satisfy

    ell|b-b'|<=|T_z(b)-T_z(b')|<=L|b-b'|.

For B_q normal of variance q>0, the increment J=T_z(B_q) has a density
k_(q,z), and, as measures in w,

    (ell/L) phi_(ell^2 q)(w)
       <=k_(q,z)(w)
       <=(L/ell) phi_(L^2 q)(w).                         (FBO1.1)

Here phi_v is the centered Gaussian density of variance v. Indeed T_z is
absolutely continuous with derivative in [ell,L] almost everywhere; its
inverse is absolutely continuous with derivative in [1/L,1/ell]. Also
|w|/L<=|T_z^(-1)(w)|<=|w|/ell. Substitute these facts in the ordinary
one-dimensional change-of-variables density. The inequalities hold for
every state as measure inequalities, so no spatial derivative of T_z or
joint differentiability in the state is needed.

The same conclusion applies to the heat-smoothed map

    T_(z,rho)^sm(b)=P_rho T_z(b),  rho>=0,

because it remains odd and has derivative between ell and L. In particular
its value at zero is zero. This applies to the actual current interpolation
M_s=P_(q-s)T_z(B_s): its conditional increment density has (FBO1.1) with
q replaced by s, uniformly in the remaining duration q-s.

## FBO2. Composition gives the strongest finite-block Gaussian comparison

Use backward transport X'=-V. Fix n scalar Brownian intervals of lengths
q_j>0 at deterministic physical ages a_j, followed by observation at a
fixed physical time t>=max a_j. Between intervals use ONLY deterministic
transport. At interval j add T_(j,Zpre)(B_(q_j)) to velocity, with a fresh
independent Brownian mark; every map has the bounds in FBO1. State and
physical-age dependence of the map may be arbitrary Borel dependence.

Let d_j=t-a_j be the physical age remaining after interval j, and put

    A_t(x,v)=(x-tv,v),
    C_ref=sum_(j=1)^n q_j (-d_j,1)(-d_j,1)^T.           (FBO2.1)

Starting at z_0 at physical age zero, the endpoint transition measure is
bounded below and above by

    (ell/L)^n Normal(A_t z_0,ell^2 C_ref)
       <=Law(Z_t|z_0)
       <=(L/ell)^n Normal(A_t z_0,L^2 C_ref).            (FBO2.2)

This is a comparison of measures and also makes sense for singular
C_ref. Proof: each jump kernel dominates (ell/L) times the corresponding
state-independent ell-amplitude Gaussian jump kernel. Deterministic
transport preserves measure inequalities. Compose the n nonnegative
Markov kernels and factor out (ell/L)^n. The reference composition is
exactly the displayed Gaussian. Apply the upper envelope similarly.
This avoids differentiating a state-dependent stochastic flow.

The covariance is positive definite precisely when at least two positive
q_j have different remaining ages. In fact

    det C_ref=sum_(i<j) q_i q_j(d_i-d_j)^2.              (FBO2.3)

Thus two intervals separated by positive physical transport already
supply a full two-dimensional phase density. A third interval is covered
by the same formula; it is not needed for nondegeneracy.

For a compact set of starting states and any fixed compact target box D
of positive Lebesgue measure, the lower Gaussian envelope has a positive
minimum on their product whenever C_ref is positive definite. Therefore
there is m_*>0 and a common probability measure lambda_D on D such that

    Law(Z_t|z_0)>=m_* lambda_D   for every allowed z_0.   (FBO2.4)

The same common submeasure works for arbitrary mixtures of those starts,
including two different label-conditioned initial priors. Constants are
uniform if n is fixed, current sizes and total physical time lie in fixed
compact ranges, and at least one separation |a_i-a_j| has a fixed positive
lower bound. No continuity of coefficients in physical time or position
is being assumed.

## FBO3. Explicit two-block formula and operational-noise-time average

Take a first interval at physical age zero, transport for tau>0, and a
second interval at physical age tau. Starting at (x_0,v_0),

    V_1=v_0+T_(0,z0)(B_(q1)),
    X_1=x_0-tau V_1,
    V_2=V_1+T_(1,X1,V1)(B_(q2)).                        (FBO3.1)

The endpoint joint density is, almost everywhere,

    p(x,v)=(1/tau) k_(q1,z0)((x_0-x)/tau-v_0)
                 k_(q2,(x,(x_0-x)/tau))(v-(x_0-x)/tau). (FBO3.2)

This follows by first changing variables V_1 to X_1 and then using the
conditional second velocity density. Its triangular structure is valid
for Borel state dependence. The reference covariance is

    C_ref=[[q1 tau^2,-q1 tau],[-q1 tau,q1+q2]],
    det C_ref=q1 q2 tau^2>0.                            (FBO3.3)

Inside the second operational Brownian interval use the ACTUAL interpolation

    Z_s=(X_1,V_1+P_(q2-s)T_(1,X1,V1)(B_s)),  0<s<=q2.

By FBO1 its transition density has the same two-block Gaussian comparison
with q2 replaced by s. For every fixed theta in (0,1), the common minorization
(FBO2.4) can therefore be chosen uniformly for theta q2<=s<=q2, under the
same compact block-parameter assumptions. It also holds for the normalized
operational observation average

    [(1-theta)q2]^(-1) integral_(theta q2)^(q2) Law(Z_s)ds. (FBO3.4)

Physical time remains exactly tau throughout this inserted interval.
That fact is essential when comparing a deterministic solution color
across the two populations.

## FBO4. Quantitative color observability with the true graph projection error

Let the two initial populations have labels I=0 and I=1 and starting
priors supported in the compact set above. Let f_tau(x,v) in [0,1] be
ONE deterministic color field at their common physical time tau. For each
population define the true second-interval martingale color

    zeta_s=E[f_tau(X_1,V_1+T_(1,X1,V1)(B_(q2)))
                                     | X_1,V_1,B_s].     (FBO4.1)

Let brackets denote the normalized s average in (FBO3.4). The phase
minorization and f^2+(1-f)^2>=1/2 give

    sum_(i=0,1) <E_i|f_tau(Z_s)-i|^2> >=m_*/2.          (FBO4.2)

Consequently the explicit observability inequality is

    sum_(i=0,1) <E_i|zeta_s-i|^2
                         +E_i|zeta_s-f_tau(Z_s)|^2> >=m_*/4.          (FBO4.3)

This uses the elementary square inequality and keeps the instantaneous
phase color projection error. It is not permissible to identify zeta_s
with f_tau(Z_s) without that term.

If the true terminal endpoint colors have squared deficits

    d_i=E_i|f_tau(Z_(q2))-i|^2,

conditional Jensen gives <E_i|zeta_s-i|^2><=d_i. Thus

    d_0+d_1+sum_i <E_i|zeta_s-f_tau(Z_s)|^2> >=m_*/4.    (FBO4.4)

At the endpoint s=q2 itself, the projection error vanishes and the
stronger direct endpoint comparison is d_0+d_1>=m_*/2. Operational
averages are included because their colors are the martingale colors
used in the graph-clock equations, not because endpoint minorization
requires an averaging argument.

## FBO5. Original collision energy pays the within-interval projection error

Suppose the original scalar Levy kernel at a second-interval prestate H
has lower bound lambda|w|^(-1-sigma), sigma=2alpha in (0,2). The Gaussian
upper envelope in FBO1 implies, for any bounded measurable phase color,

    E|f(H+T_H(B_q)e_v)-f(H)|^2
                                       <=C q^alpha Gamma_K(f)(H),

    E|f(H+P_(q-s)T_H(B_s)e_v)-f(H)|^2
                                       <=C s^alpha Gamma_K(f)(H).      (FBO5.1)

To check the density comparison, the supremum of
|w|^(1+sigma) phi_(L^2q)(w) is C q^(sigma/2); combine with the original
kernel lower bound. Conditional Jensen for zeta_s and the squared triangle
inequality then give

    E|zeta_s-f(H+M_s e_v)|^2
                                       <=C q^alpha Gamma_K(f)(H)      (FBO5.2)

uniformly for 0<=s<=q. This is the ORIGINAL energy at the SAME prestate,
not a receiving measure. For a fixed deterministic block that prestate
energy is a trace quantity and is explicitly retained as such.

On an actual original marked-clock occupation with q in a compact annulus
[q_-,q_+], the compensator converts the right side into

    C [integral_(q_-)^(q_+) q^alpha nu(dq)] E_original
          =C log(q_+/q_-) E_original,                  (FBO5.3)

for normalized within-interval averages. Thus this finite-annulus graph
projection error really is energy-paid on the original physical clock.
FCR supplies its full-q weighted counterpart. No conditioning on a future
favorable clock event is used to establish (FBO5.3).

## FBO6. Physical transport and disclosure seams must still be retained

The preceding observability theorem is a statement about block transitions
and specified endpoint/projection color errors. It does not automatically
transfer a source budget through a deterministic conditioned clock.
For a classical field F(r,x,v) define the exact two-block color increments

    Delta_1=F(0,x_0,V_1)-F(0,x_0,v_0),
    D_tr=F(tau,X_1,V_1)-F(0,x_0,V_1),
    Delta_2=F(tau,X_1,V_2)-F(tau,X_1,V_1).

Their sum is the endpoint-minus-initial color. Therefore

    E|F(tau,X_1,V_2)-i|^2
       <=4 E[|F(0,x_0,v_0)-i|^2
                          +|Delta_1|^2+|D_tr|^2+|Delta_2|^2].         (FBO6.1)

Along the transport gap,

    D_tr=integral_0^tau (partial_r-v partial_x)F
                                   (r,x_0-rV_1,V_1)dr. (FBO6.2)

For the original backward PDE this derivative equals -L_KF-h. It is NOT
just the physical source -h. The heat-martingale color also has the initial
disclosure seam
E[F_post|prestate]-F_pre; its square is bounded by the corresponding
jump increment square, but the seam itself must be included in an exact
first-order balance. These are the actual different-physical-time and
disclosure contributions; the finite-block density calculation removes
neither of them.

For a genuinely finite-activity generator of total rate Lambda_A,
Cauchy--Schwarz gives |L_A F|^2<=Lambda_A Gamma_A(F), and hence

    E|D_tr|^2<=2tau Lambda_A E integral_0^tau Gamma_A(F)(gap state)dr
                                    +2tau^2||h||_infinity^2.          (FBO6.3)

This is a legitimate finite-model source/energy corollary. Its factor
Lambda_A diverges when an unrestricted microscopic clock is restored,
and the gap-state measure under a conditioned block must not be replaced
by an original occupation without its probability/compensator accounting.
Alternatively, an original unconditional stopped near-extremal endpoint
bound can be restricted to a positive-probability block event and divided
by that probability AFTER it is proved. Optional identities must not be
reapplied under future-clock conditioning.

## FBO7. Exact remaining full-clock obligation

For two or three blocks, full phase minorization and the associated color
observability are quantitative and require no state regularity of the
odd tail maps. The step-count factor is (ell/L)^n. Naively multiplying
that factor over infinitely many small intervals gives zero; it is not
a full-clock estimate. Nor may physical time be relabeled as operational
noise time, or colors at different physical clocks be compared as if
they were one deterministic field.

A useful next result must retain ALL the actual small intervals between
and inside the selected blocks and prove enough of this phase/operational
observability survives, or control their effect using actual solution
energy and the explicit seams. The present theorem makes the finite-block
mechanism exact but does not settle that stability question or the target.
