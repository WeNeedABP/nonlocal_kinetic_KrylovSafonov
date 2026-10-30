# A quantitative coupling at the scalar-cutoff information gate

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: proved actual-law coupling and exact sufficient closure criterion.
The unrestricted communication theorem remains unproved.

Inputs: FAS, ../2026-10-29-window/coupling_finite_annulus_scalarization_rate_gate.md,
0235351bbb0dbf7114c29642635ade30c0b118bc; DLS,
cutoff_downward_scalarization_linear_rate.md; OLU,
../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md,
dff516979027fa63cb85d0d789f7e5fd17514f06. The coupling below is derived
directly from actual semimartingale characteristics and needs no
state-Markov representation or phase density.

## CGC1. The scalar-large-mark hypothesis and exact coupling

Fix T<infinity, 0<sigma<2, d>=1, 0<delta<=1 and c>0. Let P_delta be an
EXISTING conservative kinetic semimartingale law in a filtration retaining
an initial bit I and initial phase (X0,V0). Assume X'=V, zero continuous
velocity martingale, zero symmetric-truncation drift, and actual predictable
even multiplier

    k_t(w)=c on |w|>delta,
    lambda<=k_t(w)<=Lambda on |w|<=delta.               (CGC1.1)

The small-mark row may depend arbitrarily on the past, the tag and phase.
No initial moment is needed. The stable upper constant includes c.

Let N^>delta be the actual jump measure restricted to |w|>delta.
Its compensator c 1_(|w|>delta) nu(dw)dt is deterministic and has finite
rate. The exponential formula for bounded mark functions therefore
identifies N^>delta as a Poisson random measure with that intensity in
the retained filtration: condition at the start of each time interval
and solve its bounded exponential martingale identity. In particular
its future increments are independent of the initial bit and phase.
This fact does not assert independence from the actual SMALL future
martingale, whose coefficient may respond to these Poisson jumps.

Write L^>delta for the finite sum of these actual large jumps. Then

    V_t=V0+L^>delta_t+M^delta_t,                         (CGC1.2)

where M^delta is the compensated small-jump martingale. There is no
extra annular drift: integral_(delta<|w|<=1) w k_t(w)nu(dw)=0 by evenness,
and this annular integral is absolutely convergent for fixed delta.
The large sum itself exists pathwise because its jump count is finite;
no absolute first moment of its unbounded marks is required.

Extend this probability space by an independent scalar small-jump Levy
martingale L^<=delta with multiplier c on |w|<=delta. Define

    V^0_t=V0+L^>delta_t+L^<=delta_t,
    X^0_t=X0+integral_0^t V^0_s ds.                     (CGC1.3)

This is the literal free scalar kinetic law with multiplier c from the
SAME initial tagged phase probability. Its full stable noise is independent
of that initial probability. The actual and reference paths share all
large jumps, including their heavy tails.

Both small martingales are square integrable, with

    E |M^delta_T|^2 <=Lambda |S^(d-1)| T
                                  delta^(2-sigma)/(2-sigma),
    E |L^<=delta_T|^2 =c |S^(d-1)| T
                                  delta^(2-sigma)/(2-sigma).

Doob's inequality and (CGC1.2)--(CGC1.3) consequently give

    E sup_(t<=T)|V_t-V^0_t|^2 <=C T delta^(2-sigma),
    E sup_(t<=T)|X_t-X^0_t|^2 <=C T^3 delta^(2-sigma).   (CGC1.4)

The cross term can also be removed by independence of the newly added
small noise, but the elementary sum-of-squares bound suffices. Constants
depend only on d,sigma,c,Lambda. Infinite moments of the common initial
law or the common large jumps do not occur in these DIFFERENCES.

Thus scalar weak convergence at delta->0 has a genuine strong path
coupling, uniformly over all original small-mark feedback. This does
not imply unsmoothed total-variation convergence. The actual endpoint
countertest in cutoff_scalar_weak_limit_endpoint_tv_obstruction.md is
consistent with precisely this distinction.

## CGC2. Tagged Gaussian observation has an explicit total-variation error

Let J=[a,b] compactly inside (0,T], let U be uniform on J, independent
of the coupled paths, and add independent G~N(0,I_d). For h>0 denote by
nu_delta^h and nu_0^h the joint laws

    (I,U,X_U+hG),             (I,U,X^0_U+hG).

Condition on the coupled paths, their common I and U. Translation of the
Gaussian density gives

    TV(N(x,h^2 I),N(y,h^2 I)) <=C_d min(1,|x-y|/h).

Convexity of total variation and Cauchy--Schwarz in (CGC1.4) yield

    TV(nu_delta^h,nu_0^h)
       <=C_T min(1,delta^(1-sigma/2)/h).               (CGC2.1)

The time variable and the initial bit are RETAINED, not integrated out
before taking total variation.

For any joint probability nu of a bit and an observation, let

    Risk(nu)=inf_g nu{g(observation)!=I},

where g runs over Borel binary classifiers. Its change under two joint
laws is at most their total variation, since every classification loss
takes values in [0,1]. Hence

    |Risk(nu_delta^h)-Risk(nu_0^h)|
                   <=C_T delta^(1-sigma/2)/h.          (CGC2.2)

For a fixed original initial probability with both tag masses positive,
the free scalar law has a strictly positive unblurred Bayes risk on J.
Indeed its spatial noise at time t has characteristic

    exp[-c c_(d,sigma) t^(1+sigma)|xi|^sigma/(1+sigma)].

Its density is strictly positive everywhere (for example, use the
positive Gaussian-subordination representation of the isotropic stable
law). Each tagged spatial subprobability is therefore a positive
mixture of translates of this density. If p_i(t,x) are these two
subdensities, then

    r_*=(1/|J|) integral_J integral min(p_0,p_1) dx dt >0. (CGC2.3)

Gaussian observation is further randomization, so
Risk(nu_0^h)>=r_* for every h>=0. If both tag masses are bounded below
and the initial phases stay in one fixed compact set, r_* has a
strictly positive lower bound depending only on that compact set,
the mass bound, J and the scalar stable parameters.

## CGC3. An exact sufficient information estimate

Put kappa=1-sigma/2>0. Suppose a family satisfying (CGC1.1) and the
same initial tagged law had scales h_delta such that

    delta^kappa/h_delta ->0,
    Risk(nu_delta^(h_delta)) ->0.                     (CGC3.1)

Then (CGC2.2)--(CGC2.3) would give r_*<=0, a contradiction. Thus (CGC3.1)
is a concrete sufficient closure theorem for the FAS reduction.
One convenient prospective scale is

    h_delta=delta^(kappa/2);

the paid comparison error would then be O(delta^(kappa/2)). What is
missing is a tag estimate robust at this observation scale.

The explicit guarantees currently proved by DLS have the form

    Risk(nu_(alpha,delta)^(exp(-s)))
      <=C exp(C T delta^(-sigma)) [ell(s)/s]^theta,
    ell(s)=1+log(2+s)/log(e+log(2+s)),                  (CGC3.2)

after the fixed-alpha/fixed-cutoff interfaces in that note. Its valid
alpha limit holds at fixed s and delta. FAS4's direct classifier transfer
has a similar cutoff dependence and is no stronger for this comparison.

Combining only these paid bounds yields the prospective upper estimate

    C exp(C T delta^(-sigma))[ell(s)/s]^theta
                         +C_T delta^kappa exp(s).      (CGC3.3)

There is NO diagonal delta->0, s->infinity on which both terms in
this explicit upper estimate tend to zero. To make the second vanish,
eventually s<=kappa log(1/delta). Since ell(s)>=1, the first displayed
expression is then at least

    C exp(C T delta^(-sigma))
                         [kappa log(1/delta)]^(-theta),

which diverges. This is a statement about the adequacy of the AVAILABLE
upper estimate, not a lower bound on the true risk or a proof that a
better cutoff dependence is impossible.

A linear-alpha source bound with a cutoff-dependent exponential factor
therefore still leaves the quantitative information gate open. The
strong path coupling alone does not fix it.

## CGC4. One fixed spatial tag can be retained across every finite cutoff

There is a somewhat sharper logical formulation than choosing a separate
tag representative after each cutoff limit. First take OLU's original
tagged alpha limit Q0, with

    I=chi(t,X_t) for dt times Q0-almost every (t,path),

for one Borel function chi. For each fixed delta, make the finite-rate
positive likelihood change on this SAME Q0, replacing marks |w|>delta
by c. The changed law P_delta is equivalent to Q0 on each fixed horizon,
so it retains the EXACT SAME chi and the same tagged initial law.
It satisfies (CGC1.1), even if the smaller retained row is history
dependent. The coupling above applies to every one of these laws.

This improves bookkeeping: one need not allow chi to vary with delta.
It does not make the tag weakly closed. For each fixed delta,
Risk(nu_delta^h)->0 as h->0, because its two unblurred observation
measures are mutually singular; Gaussian approximate identities recover
the total-variation distance of two fixed finite measures. No uniform
rate at h comparable with or larger than delta^kappa follows.

The last point is a general measure-theoretic issue even with a COMMON
tag and equivalent observation measures. Here is a compact diagnostic,
not a kinetic counterexample. On the circle choose disjoint countable
dense sets A0=Q mod 1 and A1=(sqrt(2)+Q) mod 1, and fixed probability
measures q_i with positive mass at every point of A_i. Let p_(i,N) be
uniform measures on an N-point grid inside A_i, translated to within
O(1/N) of a common regular grid. Define

    mu_(i,N)=(1-N^(-2))p_(i,N)+N^(-2)q_i.

For every N the two tagged measures are carried by the SAME disjoint
sets A0,A1, and the resulting joint measures are all equivalent to
(1/2)q_0+(1/2)q_1 with the corresponding deterministic tag. Both
mu_(i,N) converge weakly to uniform circle measure and can be coupled
to it with expected distance O(1/N). At Gaussian observation scales
h_N with N h_N->infinity (using the wrapped Gaussian on the circle),
their two smoothed laws both converge to the
uniform law, and Bayes risk tends to 1/2. A fixed measurable tag,
equivalence to one common measure and a strong transportation estimate
therefore do not by themselves retain information at the limit.
No claim about stable kinetic characteristics is attached to this
static diagnostic.

## CGC5. The remaining mathematical action

The next target can now be stated without a vague weak-versus-strong
limit step: either exclude the immutable spatial tag at ONE fixed
delta, or prove for the actual common-field FAS family a uniform
classification estimate at some h_delta satisfying
h_delta/delta^(1-sigma/2)->infinity.

The new coupling pays exactly the probability-law side of that latter
criterion. It preserves the original tagged initial law, all large
jumps and all conditional small-mark feedback. The missing side is
quantitative spatial information, not existence of the scalar limit.
