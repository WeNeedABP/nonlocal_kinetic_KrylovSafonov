# Degree-one interval risks at a large fixed coarse horizon

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **LHC28**, version 1.
Status: exact coarse Gaussian flattening and a p=1 conditional ledger
interface. The native live cross-current and any auxiliary-potential
current identity remain unproved.

## 1. Fixed initial law and a compact covariance-amplitude band

Let the original initial phase law be supported on |x|+|v|<=R_0 and
carry any bounded measurable latent label vector chi. The label may
include an immutable bit, current initial raw values, or coefficient
labels taking values in a fixed compact set. No regularity of chi as a
function of phase is required.

Fix a prospective horizon T in [H,2H], with H>=1, and a positive
amplitude parameter a in a fixed band [a_-,a_+], a_->0. In the genuine
free chart the initial signal is

    z_T=(x+Tv,v).

Let Gamma_(T,a) be a fixed structural multiple a of the PKC kinetic
Gramian at remaining age T. Its velocity and position scales are
T^(1/sigma) and T^(1+1/sigma), with a fixed nonsingular correlation.
The exact Gramian inverse therefore gives uniformly

    |Gamma_(T,a)^(-1/2) z_T|
                    <=C_(a_-,a_+,d,sigma) R_0 H^(-1/sigma). (LHC1)

The x+Tv shear is included. In particular the T factor in the free
position signal is canceled by the additional T factor in its
Gaussian position width; it is not an omitted growing signal.

Standardize the observation by Gamma_(T,a)^(-1/2). The joint law of
(chi,Y_std) is a mixture of (chi,G+m(z)), where G is a standard
Gaussian independent of the entire initial state. The L1 distance
between two translated standard Gaussian densities is bounded by
C|m|. Conditioning on the SAME latent state gives

    ||Law(chi,Y_std)-Law(chi) tensor Law(G)||_TV
                        <=C R_0 H^(-1/sigma).          (LHC2)

Either conventional factor in TV can be absorbed in C. This bound
is uniform over every bounded measurable coefficient label carried
by that state, over the amplitude band and over T in [H,2H]. The
bound is on the joint experiment, not an assertion that the latent
label is initially independent of phase.

## 2. A precise degree-one posterior-potential consequence

For a positive joint measure let P(y) be its observation density and
m(y)=P(y)E[chi|Y=y]. Consider

    F_Gamma=int P(y) Phi(m(y)/P(y))dy.                 (LHC3)

Suppose chi takes values in a fixed compact set and Phi is Lipschitz
on its convex hull. The expression is degree one in the actual joint
measure and invariant under an invertible change of output variables.
Using standardized output, let bar chi=E chi. From LHC2,

    int P|E[chi|Y]-bar chi|dy<=C_chi R_0 H^(-1/sigma).

Indeed write m-P bar chi=(m-g bar chi)-(P-g)bar chi and use the
joint total-variation bound. Consequently

    |F_Gamma-Phi(bar chi)|
                         <=C_(Phi,chi) R_0 H^(-1/sigma). (LHC4)

The same reasoning gives the corresponding modulus-of-continuity
bound when Phi has a fixed concave modulus, including a fixed Holder
power. This makes the exact needed regularity assumption explicit.
Mere boundedness of Phi is not sufficient: a discontinuous threshold
at a tied posterior can fail to converge to its value at that tie.

In particular, for two actual covariances in the declared amplitude
band their potential difference tends uniformly to zero as H grows.
The labels may vary with alpha and j as long as their ranges and the
modulus of Phi are uniform. No coefficient derivative or latent phase
density is used.

A general bounded Bayes-loss family gives an even simpler version.
If 0<=L_a(chi)<=M_L and
`F_Gamma=int inf_a int L_a(chi)dmu_y dy`, the infimum is Lipschitz in
its joint experiment with constant M_L. Thus

    |F_Gamma-inf_a E L_a(chi)|
                       <=C M_L R_0 H^(-1/sigma).        (LHC5)

This statement permits infinitely many decisions. It is uniform in
all their measurable bounded loss labels. For signed uniformly bounded
losses use the corresponding absolute bound. There is no unseen
normalization of each posterior or decision.
The infimum and its decision rules are understood in their measurable
sense; a compact decision set with losses continuous in the decision,
as for the interval family here, is sufficient.

## 3. Application to the native expanded raw interval risk

Use RHI's normalized losses L_a(W_0) with
`a in [-eta,delta+eta]`, delta=alpha log L and
eta=C_M alpha log L. On the prescribed compact initial phase set,
AHB and the classical approximation bound raw overshoot by
C alpha+o_j(1). Hence

    sup_a L_a(W_0)<=1+eta/delta+C/log L+o_j(1)

is uniformly bounded after the fixed-alpha classical limit. LHC5
therefore applies, including to bounded coefficient labels attached
to that same initial state whenever the declared potential is
Lipschitz in those moments.

For the original immutable bit, the infimum is exactly
min(pi_0,pi_1), independent of the expanded decision range. The
actual raw-label Bayes risk differs by at most E|W_0-I|/delta, which
is O(1/log L). Initial own-gray deletion removes O(1/log L) mass,
and its literal zero/paid receiving convention remains RHI's. Thus
for every fixed sufficiently large H,

    E_interval^coarse
       =min(pi_0,pi_1)+O(H^(-1/sigma))+O(1/log L)+o_j(1), (LHC6)

uniformly over the positive covariance-amplitude band, up to the
corresponding original fixed core/prior constants. Covariance-band
differences of this degree-one coarse risk are O(H^(-1/sigma)) plus
the displayed native error.

H is selected as a large but FIXED structural number BEFORE alpha
is sent to zero. The exact CPB/AHB fixed-strip constants may depend
on that H. They remain constants and do not change the fact that
positive powers of alpha dominate any fixed powers of log(1/alpha).
No alpha-dependent long-horizon normalization has been used.

If a proposed auxiliary-current identity multiplies its coarse
potential difference by a different H-dependent factor than the main
coarse face, that relative factor must still be checked. LHC does not
assert that an absolutely small boundary term is absorbable against
an unspecified boundary normalization. It supplies the precise
uniform covariance-band difference for such a check.

## 4. Why p=1 is now a legitimate simpler current interface

PKC's pointwise kernel proof uses positivity and the Euler upper
bound. It also applies at p=1 to the unweighted degree-one interval
risk

    E^T(t)=int B^T(t,y)dy.                            (LHC7)

There is no reference weight and no actual rare-risk denominator:
the first variation is simply the active normalized loss L_(a_y).
No output padding is needed for boundedness at a fixed classical
stage. The actual kinetic covariance ODE is unchanged, and its
negative exponent is the fixed finite structural number gamma=C_*.
It need not be below one.

All RHI receiving and same-output adverse errors are positive powers
of alpha, apart from the already removed fixed-alpha classical
errors:

    native error O(alpha/log L),
    true nonzero receiver O(alpha+sqrt(alpha)/log L).

At a polynomial-log Gaussian floor r_f=L^(-sigma K_f), replacing their
weights by r_f^(-gamma) costs only a fixed power of L. Both still
vanish. The raw expanded-interval fine tail can be chosen with a fixed
L exponent larger than sigma K_f gamma. Thus, if the actual signed
cross-current plus its once-retained native reserve had vanishing
weighted negative total, the same coarse-versus-fine contradiction
would hold at p=1 even for gamma>=1. Horizon averaging is optional
for those already-paid terms.

This removes the singular beta shift from the outstanding source.
It does not remove the changing active interval. In the notation of
RHI17, its exact cross term remains the product of the raw label
first difference and the Gaussian first difference, with the current
active decision held at that output. No source estimate follows
merely from setting p=1.

## 5. Exact joint-convexity identity and its remaining coefficient defect

For the unnormalized hinge write
`l_a(f)=dist(f,[a,a+r])`, r=1-delta. It is jointly convex in (f,a).
At an interior active decision a_s choose a measurable subgradient
xi_s(f) in partial_f l_(a_s)(f) such that

    E_S xi_s=0.                                      (LHC8)

This is the actual first-order condition in a; a fraction of a
boundary atom may be used to balance it. At a constrained boundary
decision use its literal KKT inequality instead. No equality is
assumed there.

For every actual label increment D and every other decision a_t,

    l_(a_t)(f+D)-l_(a_s)(f)-D xi_s(f)
                   >=-(a_t-a_s)xi_s(f).              (LHC9)

This is simply the supporting-plane inequality in the TWO variables;
its positive remainder is not discarded if it is needed later.
With a constant original mark coefficient, averaging the right side
under S makes it vanish by LHC8. With the actual bounded row it leaves

    -(a_t-a_s) E_S[q xi_s],                           (LHC10)

which need not be zero. The original same-q posterior is not the
unweighted posterior used by the active decision. Pairing the two
mark orientations produces the actual second difference of the
decision, but it does not automatically pay LHC10.
This is the COMPENSATED mark expression. Its separately declared
native drift xi_s(f)b_F must still be retained; the joint-convexity
calculation does not create a second copy of the hinge birth reserve.

There is another exact restriction: D is determined by the sender
phase and the actual mark and is independent of the added Gaussian
noise. In contrast a_t-a_s can vary with that output noise. The
positive joint-convexity remainder in LHC9 measures their mismatch.
A useful current estimate would have to exploit this actual relation
or the native fold reserve. No such estimate is claimed here.

Sources: PKC28 v2 `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`;
RHI28 v1 `7b8cb6108da54d0dbe763823c233e2c02f381f58`;
HGC28 v1 `d556e8392e794dd2b93f87667571e98fc1be79d0`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c` and CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.
The large fixed-horizon proposal is due to root. The exact uniform
coarse-experiment estimate and the p=1/joint-convexity interface are
derived here. Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
