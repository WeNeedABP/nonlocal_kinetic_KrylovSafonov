# The exact radial age-weight debt and its native projection gate

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **RWT37**.
Status: proved measure identities and auxiliary potential bounds;
independent audit requested. No complete physical-current estimate.

## 1. Context, sources, and scope

The root proposed examining the age-dependent mark weight from the
Gaussian shift estimate min(|w|^2 tau^(-2/sigma),1). This note computes
its exact telescoping debt. It distinguishes a decreasing prediction
potential from an increasing Bayes risk, and identifies precisely what
is paid once a coefficient potential really uses native curvature.

Read AWC37, `challenge_amplitude_averaged_whole_copy_and_boundary_debt.md`,
exact `796838cfa664f97709519a3596357053e7185f1e`, with independent audit
`1f5d4517f57b7c3b527bac3b8110ca715c7d3894`; KHG37,
`repair_knapsack_curvature_headroom_and_exact_raw_gain.md`, exact
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; HPR's exact reconstruction,
`../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
exact `21d444640e21f14562faea66169944a3793e6160`; and the primary
Hao--Zhang article <https://arxiv.org/html/2609.15534v1>, section 2.1
through Theorem 2.7. Also read RPC30,
`../../2026-11-18-afternoon-continuation/notes/root_intrinsic_radial_feature_budget_obstruction.md`,
exact `ab637eabefe1e31384567f4442c5cd510f66e616`, with audit
`55bda34c82ebf26f20b3235de1689f980b5abfe4`.

The primary local proof does not contain the nonlocal identity below.
We are computing an auxiliary weight, not declaring that a complete
nonlocal entropy current has been reduced to this weight. In particular
the bound on a Gaussian coefficient shift is not by itself a bound on
all simultaneous height, transport, receiving, and copy terms.

## 2. The normalized mark measure and its exact logarithmic motion

Let 0<sigma<2, beta=sigma/2, and

    nu(dw)=c_nu |w|^(-d-sigma)dw,
    eta_tau(w)=tau min(|w|^2 tau^(-2/sigma),1),
    Z_sigma=int eta_tau(w)nu(dw)
            =c_nu |S^(d-1)|[1/(2-sigma)+1/sigma].     (W1)

The value of Z_sigma is independent of tau. Define the probability
measure pi_tau(dw)=eta_tau(w)nu(dw)/Z_sigma. It is isotropic, even,
and is the dilation of pi_1 by tau^(1/sigma).

The two radial pieces have EXACT masses

    pi_tau(|w|<tau^(1/sigma))=beta,
    pi_tau(|w|>tau^(1/sigma))=1-beta.                 (W2)

At fixed nonzero w, in logarithmic age u=log tau,

    partial_u pi_tau(dw)=v_tau(w)pi_tau(dw),
    v_tau(w)=1                 if |w|>tau^(1/sigma),
            =1-2/sigma         if |w|<tau^(1/sigma).  (W3)

There is no boundary delta measure: eta_tau is continuous at the
joining radius. Therefore

    int(v_tau)_+d pi_tau=int(v_tau)_-d pi_tau=1-beta,
    int |partial_u pi_tau|=2(1-beta).               (W4)

The weights are finite at every age, but they MOVE through infinitely
many mark scales as tau tends to zero. Merely observing finiteness in
W1 does not supply an age-independent coefficient-label budget.

## 3. Exact finite dilation distance

For any b>=1, the positive mass of either signed difference is

    int(d pi_tau-d pi_(tau/b))_+
      =int(d pi_(tau/b)-d pi_tau)_+
      =1-b^(-(1-beta)).                            (W5)

Here the convention is total variation distance of probabilities,
not twice that distance. To prove W5, put x=log|w| and x0=log(tau)/sigma.
The radial log-density, including its normalization, is

    f_tau(x)=sigma(2-sigma)/2 *
       exp((2-sigma)(x-x0))   for x<=x0,
       exp(-sigma(x-x0))      for x>=x0.             (W6)

The angular probability is the same for both measures. The two
densities cross once, at x*=x0-(log b)/2. Their cumulative values there
are beta b^(-(1-beta)) and 1-(1-beta)b^(-(1-beta)); their difference is
W5. Equivalently, the crossing radius is
tau^(1/sigma)b^(-1/2). As b decreases to one, W5/log b tends to
1-beta, consistently with W4.

## 4. The weighted telescope with both edge terms

Let V(w,tau)>=0 be any measurable family for which the displayed
integrals exist. It may be a coefficient prediction potential. Write
<pi,V>=int V(w)d pi(w). For 0<epsilon and b epsilon<=R, changing
variables r=b tau in the second term gives the EXACT identity

    int_epsilon^R <pi_tau,V(.,tau)-V(.,b tau)> d tau/tau
      =int_epsilon^(b epsilon) <pi_tau,V(.,tau)> d tau/tau
       -int_R^(b R) <pi_(tau/b),V(.,tau)> d tau/tau
       +int_(b epsilon)^R <pi_tau-pi_(tau/b),V(.,tau)> d tau/tau.
                                                               (W7)

The fine edge is positive and the coarse edge negative. If
0<=V(w,tau)<=B(tau), then the last integral is at most

    [1-b^(-(1-beta))] int_(b epsilon)^R B(tau)d tau/tau. (W8)

For a bounded decreasing prediction potential this is a genuine
upper bound on its nonnegative scale-difference integral. The weight
mismatch W8 cannot be deleted merely because V itself decreases.
Its positive density is on the larger-radius side of the crossing
in section 3. In the infinitesimal version this is the pre-peak
branch |w|>tau^(1/sigma), with logarithmic growth coefficient one.

For an increasing nonnegative Bayes risk Rrisk(w,tau), the exact
identity has the opposite signs:

    int_epsilon^R <pi_tau,Rrisk(.,b tau)-Rrisk(.,tau)> d tau/tau
      =int_R^(b R) <pi_(tau/b),Rrisk(.,tau)> d tau/tau
       -int_epsilon^(b epsilon) <pi_tau,Rrisk(.,tau)> d tau/tau
       +int_(b epsilon)^R <pi_(tau/b)-pi_tau,Rrisk(.,tau)> d tau/tau.
                                                               (W9)

Now the coarse edge is positive, and the positive interior comes
from the smaller-radius/post-peak side. Its logarithmic derivative
coefficient there is 2/sigma-1. After integration over marks, its
total positive mass is again exactly 1-beta, not 2/sigma-1.

Equations W7 and W9 reconcile the two descriptions. Choosing the
opposite potential changes which radial branch is adverse, and
also changes the signs of the edges. One cannot take the favorable
branch from one identity and the favorable edge from the other.

## 5. Gaussian coefficient potentials to which the algebra applies

At one fixed physical time, fix the actual prior mu and a bounded
measurable coefficient label q_w(z), with |q_w|<=b_row. For a positive
Gaussian covariance C, put

    V_w(C)=int |K_C*(q_w mu)|^2/(K_C*mu)dy,
    B_w=int |q_w|^2dmu,
    R_w(C)=B_w-V_w(C).                              (W10)

Conditional Cauchy--Schwarz gives 0<=V_w(C)<=B_w<=b_row^2.
Gaussian garbling makes V_w decreasing in covariance and R_w
increasing. Thus W7 or W9 applies along a monotone diagonal kinetic
covariance scale. For a random normalized covariance one may first
use AWC's deterministic eigenvalue brackets, keeping the correlated
shape-dependent dilation b inside its expectation. No covariance
order between two actual future sample paths is needed or claimed.

Even in the simple fixed-b case, W7 only yields a fine edge bounded
by b_row^2 log b PLUS

    b_row^2 [1-b^(-(1-beta))] log(R/(b epsilon)).      (W11)

This can diverge as epsilon decreases. The exact radial mismatch
factor tends to zero as sigma increases to two, but no uniform
near-two control of every other constant or of a complete physical
estimate is asserted. A finite fractional occupation loss would
still require deriving its actual evolution inequality and endpoints.

The density-power coefficient potential in Hao--Zhang is different
from W10. Its comparison with a nonlocal current, including all
radial remainders, must be proved separately. There is no automatic
small power parameter multiplying W11 in the hinge problem.

## 6. What native curvature really pays

At the same fixed physical time, let d_i(z,w)=delta_w^2 f_i(z), and
define the finite source measure at each mark

    mu_(i,w)(dz)=|d_i(z,w)|mu(dz),
    j_i(w)=mu_(i,w)(all),
    J_total=sum_i int J_i(z)mu(dz)
           =(1/2)sum_i int j_i(w)nu(dw).             (W12)

This is a marked source measure, not a new physical law. Its exact
Gaussian prediction potential is

    V^native_(i,w)(C)
       =int |K_C*(q_w mu_(i,w))|^2/(K_C*mu_(i,w))dy,
    0<=V^native_(i,w)(C)<=b_row^2 j_i(w).             (W13)

Use value zero when j_i(w)=0. Since eta_tau<=tau,

    sum_i <pi_tau,V^native_(i,.)(C_tau)>
                   <=2 b_row^2 tau J_total/Z_sigma. (W14)

Consequently its entire positive age integral obeys

    int_epsilon^R sum_i <pi_tau,V^native_(i,.)(C_tau)>d tau/tau
              <=2 b_row^2 (R-epsilon)J_total/Z_sigma. (W15)

The same estimate pays a positive interior term in W7 bounded by
pi_tau. The increasing-risk version uses pi_(tau/b) and is no larger
up to that explicitly smaller age factor. Thus the actual PGC
integrated full-curvature budget makes a GENUINE native-weighted
coefficient potential finite after physical-time integration, with
the declared extra finite horizon factor. This statement contains
no hidden infinite radial label cost.

## 7. The projection/current interface remains open

The conditioning measure in W13 is |d_i|mu. The original physical
coefficient in W10 is conditioned using mu. These are not the same
posterior. In elementary notation, recovering an unweighted
conditional coefficient from a curvature-weighted one requires
conditional curvature denominators and covariance terms. Those
denominators can vanish where d_i=0, and ellipticity does not give
a positive lower bound for them. Equivalently, the bounded Hilbert
label q_w sqrt(|d_i|) does not factorize q_w with a uniformly bounded
dual profile: recovering q_w divides by sqrt(|d_i|).

KHG does provide an exact projected raw resource on the NEW actual
selected law:

    gain>=kappa_h int_E |A_bar-lambda d_i|nu/2
                       +lambda(eta+kappa_h J_i).     (W16)

If a complete adverse current can be written as a controlled
multiple of that raw residual plus a W13-type native potential,
then W15 and W16 are legitimate budgets for it. This is a useful
concrete interface, not a proved representation. In particular
A_bar is averaged over the observer BEFORE the absolute value in
W16; it does not control E_N |A_N-lambda d_i|. A conditional
Gaussian coefficient calculation cannot exchange that order.

The result here is the exact measure debt W5--W9 and the honest
native-weighted budget W13--W15. The missing step is the projected
complete-current identity, including the original material source,
true receiving heights, decision adaptation, and literal copy. No
target theorem, actual-law counterexample, or finite unrestricted
Hilbert factorization is claimed.
