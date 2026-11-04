# A quantitative spatial-variation debt for every faithful sharp proxy

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: VPD. This is a necessary complexity estimate for a
hypothetical sharp failure family, not a variation upper bound.

## VPD1. Exact actual-law setting

Work in one spatial dimension. Let (I,X,V) be an actual conservative
stable kinetic law with the TFS hypotheses: X'=V, cadlag V, no continuous
velocity martingale part, zero symmetric-truncation drift, and a
predictable increment-even row between the fixed stable bounds
lambda, Lambda at order 0<sigma<2. The row may depend on the whole
past. Both initial tag probabilities are at least p_*>0, and the
initial phase lies in one fixed ball of radius R_0. If the inherited
backward-law convention is X'=-V, replace V by -V throughout; evenness
and the same stable bounds make all support estimates unchanged.

Fix 0<tau<T, a nonempty open time interval J with closure in [tau,T],
and a nonempty bounded spatial interval B. Let m(t,x) be measurable
in t, continuous in x, and take values in [0,1] on J x B. Put

    V_m(t)=Var_B m(t,.),
    A_m=integral_J V_m(t)dt,
    e_m=E integral_J 1_{X_t in B}|m(t,X_t)-I|dt.           (VPD1)

Allow variation to be infinite. It is a measurable function of t:
for continuous spatial sections, the variation is the supremum of
the sums over the countable rational partitions.

Set

    gamma=2 sigma/(2-sigma)>0.

There exist c,C>0 depending only on the fixed stable parameters,
tau,T,p_*,R_0, and B, such that

    E[1_{X_t in B}|m(t,X_t)-I|]
                >= c exp[-C(1+V_m(t))^gamma]            (VPD2)

at every t where the spatial section is continuous. Consequently,
when A_m<infinity,

    e_m >= c |J| exp[-C(1+2 A_m/|J|)^gamma].             (VPD3)

Constants have been harmlessly adjusted between the two formulas.
In particular e_m=0 is impossible if A_m is finite.

The same constants work for a family of different actual laws with
the displayed common data. The proof keeps each law unchanged.

## VPD2. Recovering the exact quantitative support input

The source is TFS1.3 in

    ../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md
    4485189182ba4780faeb435e6d169f94bf32ab90.

For each initial tag and each target center in a fixed compact phase
box it proves, uniformly for t in [tau,T] and 0<r<=1,

    P(I=i, |X_t-x_*|<r, |V_t-v_*|<r)
                  >= c p_* exp[-C r^(-gamma)].          (VPD4)

Its exponent is gamma=2sigma/(2-sigma). The initial tag is an event
in the initial sigma algebra, so the theorem applies to each tag
separately at the SAME deterministic t. No density or common
transition semigroup is inferred.

The constants may depend on the fixed spatial target interval and
the velocity center. Here every velocity target is v_*=0. Hence all
the targets used below lie in one common compact phase box.

## VPD3. Partition the interval before applying full support

Choose one closed interval B' of positive length L compactly inside
B. Fix a time t with V=V_m(t)<infinity and let

    N=1+ceil(8V).

Partition B' into N closed intervals with disjoint interiors and
equal length L/N. The sum of the variations on them is at most V.
At least one interval C therefore has variation, and hence
oscillation, at most V/N<=1/8.

Because m takes values in [0,1], one of the two tags j satisfies

    |m(t,x)-j|>=1/4       for EVERY x in C.               (VPD5)

For example, if one value on C is at most 1/2, all values are at
most 5/8, so j=1 works. Otherwise every value is greater than 1/2,
so j=0 works. The weaker constant 1/4 is retained in (VPD5).

Let x_* be the midpoint of C and put

    r=min(1,L/(4N)).

Then (x_*-r,x_*+r) lies inside C. Apply (VPD4) for this j, x_*, and
v_*=0. On that phase event the actual deficit is at least 1/4 and
X_t lies in B. Therefore

    E[1_{X_t in B}|m(t,X_t)-I|]
       >= (c p_*/4) exp[-C r^(-gamma)]
       >= c' exp[-C'(1+V)^gamma].

The last inequality uses N<=2+8V and the fixed L. This proves
(VPD2). If V=infinity its right side is interpreted as zero.

The selected interval and wrong tag depend only on the deterministic
profile and the deterministic time. They do not select or modify a
path population. Uniformity of (VPD4) over all the indicated targets
justifies their use without any measurability of an optimizer.

## VPD4. Time integration and inversion

If A=A_m is finite, the set

    G={t in J:V_m(t)<=2A/|J|}

has measure at least |J|/2; when A=0 the assertion holds with all
good times. Integrating (VPD2) over G proves (VPD3).

For e_m>0, inversion gives the explicit lower bound

    A_m >= (|J|/2)
           [ { C^(-1) [log(c|J|/e_m)]_+ }^(1/gamma)
                                                   -1 ]_+.   (VPD6)

This is a quantitative spatial-only variation debt. It requires
no temporal derivative of m and no BV compactness theorem.

## VPD5. Application to the original OLU sharp-failure laws

For a hypothetical sharp failure sequence alpha->0, use OLU's
original-law spatial proxy

    m_alpha(t,x)=|B_1|^(-1) integral_(B_1)
                                      b_alpha(t,x,v)dv,

where b_alpha is the clipped normalized common classical profile.
Its values are in [0,1], and it is continuous in x on every fixed
interior rectangle once alpha is small enough for that rectangle
to lie in the expanding sharp domain.

The actual original laws have fixed stable constants, compact
two-anchor/common-receiver initial phase data, both positive tag
masses, and a uniform moment of order
0<beta<min(1,sigma). The exact source is

    ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md
    dff516979027fa63cb85d0d789f7e5fd17514f06,

OLU1--3. In particular the uncapped actual total deficit obeys

    E integral_0^T |m_alpha(t,X_t)-I|dt
       <= C(1+R)^(1+sigma)(n+1)alpha
                         + C R^(-beta)+T P(N_T>=n),     (VPD7)

where R>=1, n is any sufficiently large integer, and N_T counts
the fixed finite selected channel on the ORIGINAL unchanged law.
Its Poisson upper tail is at most (e qT/n)^n for n>qT.

Choose

    n=ceil(C_0 log(2/alpha)),
    R=[alpha(n+1)]^(-1/(1+sigma+beta)).

For sufficiently small alpha, R>=1 and the count tail is at most
alpha^2. Hence, with theta=beta/(1+sigma+beta)>0,

    E integral_0^T |m_alpha(t,X_t)-I|dt
                  <= C [alpha log(2/alpha)]^theta.      (VPD8)

All constants are independent of alpha. This is a convenient,
nonoptimal choice of the recording count; it is used only to make
the logarithmic variation lower bound explicit.

Since e_(m_alpha) on J x B is bounded by the left side of (VPD8),
(VPD6) gives, for every fixed nonempty interior J x B,

    integral_J Var_B m_alpha(t,.)dt
       >= c_(J,B) [log(1/alpha)]^((2-sigma)/(2sigma))
                                                - C_(J,B)     (VPD9)

for sufficiently small alpha. In particular this spatial-only BV
integral tends to infinity on EVERY such rectangle under sharp
failure. No representative of a limiting classifier is introduced.

For the individually locally W^(1,1) spatial sections inherited
from the classical clipped profiles, this variation equals the
integral of |partial_x m_alpha|. The statement can also simply be
read in the total-variation sense, which only needs continuity
and the original tag deficit.

## VPD6. What this closes and what it does not close

VPD strengthens the variation-divergence consequence of BTR:

    counter_bv_actual_trace_compactness.md,

which repairs actual BV trace convergence under SPC's uniform
Frostman estimate. The direct proof here only uses the quantitative
tagged support theorem and the finite-alpha actual fidelity estimate.
It requires neither temporal BV nor the limiting precise
representative, and SPC is not needed.

A family whose spatial proxies have uniformly bounded numbers of
monotonicity intervals, and hence uniformly bounded spatial variation
because 0<=m_alpha<=1, cannot realize the OLU sharp-failure package
on an interior time interval. More generally (VPD9) gives a concrete
minimum amount of variation that any such failure family must create.

This does NOT bound that variation from above using the kinetic
equation. A function with a small positive Holder exponent can have
arbitrarily large total variation, so the inherited sharp global
modulus does not contradict (VPD9) by itself. No restriction on
arbitrary measurable kernels has been added to the target.

The quantitative support bound is very small for tiny target
intervals. Replacing it by an unpaid polynomial or fixed-probability
overlap would be an error. All of its stretched-exponential loss
has been retained in (VPD2)--(VPD9).

The remaining concrete obligation on this route is to obtain a
sufficient variation/oscillation upper bound for these SAME actual
common-profile spatial averages, or an alternative direct
communication estimate. The unrestricted exact target remains open.
