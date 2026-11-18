# Common-bit products: stable fine faces and the fixed-factor interface

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **KPF28**, version 1.
Status: complete product-law, stable-decoder and parameter interface;
independent audit requested. The signed binary coefficient current is
NOT established here.

The product dimension does not turn a d-dimensional mark dictionary
into an N^(dk) dictionary. The actual product jumps live on k separate
d-dimensional axes. Keeping that distinction makes fixed majority
amplification compatible with the new polynomial-rank approximation.

## 1. Exact native input and the one common original bit

Use ONE of the actual globally continued laws on which SFF27's input
has been proved, with its unchanged original bit I, fixed probabilities
pi_i>=pi_*>0, and a structural finite time strip. This includes the
declared CPB/GSM continuation used by SFF; it does not assert these
inputs for a new arbitrary comparison row.

At the fixed-alpha classical level let f_j=clip_[0,1] W_j. Assume
the exact SFF inputs

    sup_t E|f_j(t,Z_t)-I|<=C alpha+e_j,

and, inside its original growing box,

    |f_j(t,z)-f_j(t,z')|
       <=(1+C alpha)rho_0(z,z')^alpha+2e_j,
    rho_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).  (KPF1)

The true outside-box contribution is retained as an error tending
to zero at fixed alpha. The actual initial conditional phase laws
have a fixed positive beta moment, 0<beta<min(1,sigma), and the
actual common row has fixed structural stable bounds. Consequently
the conditional phase moments remain bounded on the fixed strip.
The constants may depend on pi_*.

Fix an odd integer k=2m+1 ONCE, independently of alpha, j and the
observation floor. Conditional on the single original I=i, take k
independent copies of the complete original conditional path law:

    P^(k)=pi_0 (P[.|I=0])^(tensor k)
                   +pi_1 (P[.|I=1])^(tensor k).       (KPF2)

The bit masses remain pi_i. There is no normalization at a later
time, no independent choice of k bits, and no new product stop.

The product generator is

    sum_(l=1)^k [v_l.grad_(x_l)+L_(q(t,z_l,.))^(v_l)]. (KPF3)

Its mark space is the disjoint union {1,...,k} times R^d, with measure

    sum_l delta_l tensor |w|^(-d-sigma)dw.

Blocks jump separately almost surely. Conditional independence of
their full paths and the nonatomic time compensators give no common
jump times; this can first be checked for marks above each positive
cutoff and then over a countable sequence of cutoffs. The row is
independent of the original bit and of all observation parameters.

## 2. The genuine product stable smoother

Use FRA/PEA's same two-oblique kernel K_h in EACH block, independently:

    K_h^(k)=K_h^(tensor k).

Its Fourier exponent is the sum of the k one-block exponents.
Its auxiliary generators are the 2k directions

    D_(a,l)(h)w=(-b_a h w,w) in block l,
    a=1,2, b_2=1, a_a=(lambda/4)b_a.                 (KPF4)

All other blocks have zero injection. The unchanged second family
in each block gives the uniform bound

    ||K_h^(k)||_infinity<=C_k h^(-k Q_d),
    Q_d=d(1+2/sigma).                                (KPF5)

This is uniform as b_1 tends to zero. The product kernel is strictly
positive and continuous. Uniform compact lower bounds follow by
retaining the positive second-family kernel and restricting the
first-family noise to a uniformly tight compact set.

Write h=R^sigma, R=exp(-z). Exact kinetic scaling and the stable
positive-moment estimate imply, for the one-block observation noise N_h,

    E rho_0(N_h,0)^beta<=C R^beta.                   (KPF6)

The constants are uniform in the first leg. The velocity beta moment
and the position beta/(1+sigma) moment suffice; no first velocity
moment is assumed. Adding the first family's uniformly bounded
stable noise preserves these bounds.

The joint output densities are therefore

    P_i^(k)(t,Y)=pi_i product_(l=1)^k
                         (K_h*mu_i(t))(Y_l),         (KPF7)

where mu_i(t) is the actual conditional original phase law.
This factorization holds conditional on I, not for the unconditional
mixture.

## 3. SFF's pointwise and selected log-width bounds survive stable tails

Fix 0<gamma<1 and a sufficiently small structural b>0.
For z>=z_0 and alpha z<=c_f, KPF1 separates the original-box sets

    {f_j<=b alpha z},    {f_j>=1-b alpha z}

by at least exp(-gamma z), after the declared fixed-alpha classical
errors are removed. This is the same sharp-modulus argument as SFF.

Use the nearer-set classifier in one observed block. It fails only
if the original bit error exceeds b alpha z, if the source is outside
its original box, or if the observation noise crosses a fixed
fraction of exp(-gamma z). By KPF6 the last probability is at most

    C exp[-beta(1-gamma)z].                          (KPF8)

Thus polynomial stable tails in physical distance become an
integrable exponential tail in logarithmic width. No Gaussian
tail bound is used.

Let e_i(t,z) denote the classifier's conditional error given I=i,
after the original fixed-alpha limiting error convention. Layer
cake and KPF1 give, uniformly on the declared physical strip,

    e_i(t,z)<=C/z+C exp(-c z),
    int_(z_0)^M e_i(t,z) dz<=C,
                  M<=c_f/alpha.                    (KPF9)

For the product observation, apply this same classifier in each
block and then take their strict majority. Conditional on I, its
error events are independent. Put q=(k+1)/2=m+1. A union over q
failed blocks gives

    P[majority error | I=i]<=choose(k,q)e_i(t,z)^q.

The actual original-bit Brier risk is at most the risk of this
particular classifier. Therefore, with B_(k,z)(t) denoting the
integrated product Brier risk,

    B_(k,z)(t)<=C_k z^(-q)+C_k exp(-c_k z),           (KPF10)
    int_(z_0)^M z^(q-1) B_(k,z)(t) dz<=C_k.          (KPF11)

For KPF11 use sup_z z e_i(t,z)<=C in KPF9, so
z^(q-1)e_i^q<=(sup z e_i)^(q-1)e_i. This is an amplified
layer-cake bound, not just a pointwise Markov estimate.

All statements may be integrated against any fixed finite positive
physical-time weights with a structural dominating measure.
If the fine physical time is t=T-exp(-sigma z), change variables
exactly as in SFF and dominate the shifted strips by one fixed
slightly larger strip. The prior and the bit are not refitted.

For a log-uniform declared family z_min<=z<=z_max,

    dPi(z)=dz/[z log(z_max/z_min)],

KPF11 gives

    E_Pi[z^q B_(k,z)]<=C_k/log(z_max/z_min).          (KPF12)

At finite j all source/box/modulus errors are removed at fixed alpha
on the ENTIRE predeclared finite positive-floor family. Powers of
its finite z_max may enter these errors and are paid before alpha
is decreased. No uniform-in-j zero-floor limit is asserted.

An arbitrary birth-weighted family does not automatically inherit
the k-th power of an averaged error. Its conditional-in-birth
fidelity and independence must be supplied separately. KPF9--12
are asserted for the original two conditional laws above and their
declared deterministic time weights.

## 4. Fixed dictionaries remain d-dimensional in each mark block

Suppose a one-block observed approximation on a declared h interval
has one fixed source vector b(t,z) and mark features c_h(w),

    q_h(t,z,w)=<b(t,z),c_h(w)>,
    ||b||<=B_0, ||c_h||<=C_0,
    R_H=B_0 C_0,

with its structural positive row bounds and its literal same-law
residuals retained. EWR/JOP or MOM supplies such an interface;
the allowed h mask changes c_h, not b.

On the product take the Hilbert direct sum

    b^(k)(t,Z)=(b(t,z_1),...,b(t,z_k)),
    c_h^(k)(l,w)=(0,...,c_h(w),...,0).

Then

    R_(H,k)^2=k R_H^2.                               (KPF13)

The rank is k times the one-block rank. In particular JOP's
O(J N^d) rank becomes O(k J N^d), not N^(dk). MOM's polynomial
rank is multiplied by k in the same way.

The posterior vector used in the auxiliary potential is

    n_h^(k)=K_h^(k)*(b^(k) mu_t^(k)).

It differentiates only the product probability kernel in h. The
source dictionary is fixed over the full h interval. The physical
equation at each h uses the actual axis-supported mark measure
and the corresponding component of c_h^(k).

Literal bulk/core source estimates sum over k blocks. The other
block kernels have L1 norm one. The one-sided true tail bound for
CSP's monotone entropy also sums over k blocks. For fixed k this
changes constants, not the powers of the logarithmic floor.

## 5. The safe PEA exponent has an explicit fixed-k dependence

PEA's convex pair Hessian and finite-jump inequality are Hilbert
dimension independent. Its three-point comparison applies separately
to

    D_(0,l)=A D_(1,l)-epsilon_leg D_(2,l)

and is then summed over l. The density-mismatch cost uses the norm
of b^(k), which is already included in KPF13. No isotropic
dk-dimensional Levy density is inserted.

Consequently the same proof supplies the sufficient choices

    epsilon_leg=c [max(1,k R_H^2)]^(-1/sigma),
    b_1=epsilon_leg/(1+epsilon_leg),

    0<delta<=c [max(1,k R_H^2)]^(-(1+1/sigma)),
    delta<=1/[2 k Q_d].                              (KPF14)

Constants may depend on the original d,sigma and structural row
bounds; allowing further dependence on the fixed k is harmless.
The second inequality is the actual product initial-density
integrability cap. The coarse product kernel constants also depend
on k.

Thus if R_H^2 grows like z^a for a fixed construction, the reciprocal
safe exponent grows like z^[a(1+1/sigma)]. Its Z/log-width exponent
does not become k times larger. This is an adaptation of the
unpolarized analytic interface, not a signed binary-current theorem.

## 6. Normalized coefficient-potential faces can be made small

Let A_lat be any actual Hilbert coefficient label with norm bounded
by M_*(z), and use its conditional expectations given the SAME
product observation and original I. For r=1+delta use BPF's
nonnegative corrected polarization

    Q_r=Phi_r+M_*^2 R_r,
    R_r=int[P^r-P_0^r-P_1^r].

Its exact algebra gives

    0<=Q_r<=4 M_*^2 int P^r u(1-u)+M_*^2 R_r.        (KPF15)

The label may depend on the predeclared observation family through
its fixed dictionary; no posterior refit or new color is used.

From KPF5,

    ||P||_infinity<=C_k exp[k d(2+sigma)z].

If delta z tends to zero, its delta power tends to one uniformly
in any declared fixed-k family. The BPF entropy bound then gives

    R_r/delta <=C_k B_(k,z) log(e C_k/B_(k,z)),
    Q_r/delta <=C_k M_*^2 [
             B_(k,z)/delta+B_(k,z)log(e C_k/B_(k,z))]. (KPF16)

The same estimates hold after the declared finite physical-time
average, with its total mass retained.

Suppose the chosen finite-factor construction gives

    M_*^2<=C_k z^a,       delta^(-1)<=C_k z^b,
    delta z->0,                                         (KPF17)

where the exponents a,b do not grow with the fixed product count.
Choose one odd k so

    q=(k+1)/2>a+b.                                    (KPF18)

Then KPF10 and KPF16 imply both normalized fine faces tend to zero.
For the direct-sum factor label one may use M_*^2=O(k R_H^2);
the safe choice has b=a(1+1/sigma), with any harmless larger
polynomial exponent if desired. Thus it is enough to take

    (k+1)/2>a(2+1/sigma).

The entropy term in KPF16 is smaller under the same choice.
Alternatively KPF12 supplies a selected/log-averaged version,
including the borderline exponent q=a+b with its extra inverse
logarithmic-width gain.

CSP's signed/monotone density correction also vanishes: its bound
is O(delta[1+kz] exp(C_k delta z)), while its binary part is
bounded by a fixed power of the Brier risk. This uses the exact
CSP Euler convention, not a degree-one replacement.

## 7. Coarse positivity, parameters and honest remaining scope

At a fixed coarse observation h=1, the same two conditional
product laws have uniformly positive masses on compact cores,
by their actual moment bound. The positive stable kernel has a
uniform lower bound on a fixed observation ball, independently
of the first leg. Both observed color densities there are bounded
below, and the total density is bounded above. Consequently

    R_(1+delta)^coarse/delta>=c_k>0

for small delta, uniformly over the fixed physical-time strip.
The same statement holds after a finite positive time average.
The constant may deteriorate with k, which is fixed once.

For a concrete order of limits, let L=log(1/alpha) and predeclare,
for example, z in [L^2,L^3]. Then alpha z->0, the logarithmic
family width tends to infinity, and every fixed polynomial in z
times alpha tends to zero. Each member's fixed dictionaries,
exponent, stable smoother and minimum h are chosen at fixed alpha
before removing its classical errors. One can keep the parameter
average or make a deterministic selection using the nonnegative
fine costs. The original physical law and original bit stay fixed.

KPF closes the product endpoint/rank algebra conditional on the
literal input and on whatever signed current is later proved.
It does not obtain that current by subtracting unpolarized PEA
inequalities, does not claim unrestricted phase density, and does
not remove an unpriced receiver or change an actual prior.
The AVS phase-singularity obstruction is unaffected.

Sources read in full: SFF27 v1
320742338a112dfbad318460c9729acc6d46aacc; BMA28 v2
f7212a3e3057e89d7ae34a8fdab0a908ca942835; BPF
36bbd00ea2d52419a69c013eb4575ab9efbee323; PEA
6b070a27abe74cc07f319026ce1036ddfd7f0b54; FRA
2f510031b18ab0f23d485fe1b806a6c45185c454; RQP28 v1
62246ec1d8e1772094cf98426f5eef508fa34f3b; MOM28 v1
ce55e32a8b50e593893916261fbb5f8dfbb0be6f.
The stable log-width decoder, amplified layer-cake bound and
blockwise factor/exponent assembly are derived here.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
