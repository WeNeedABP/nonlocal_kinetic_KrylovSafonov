# Two channels preserve a fixed entropy divergence while making source cost negligible

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: written auxiliary reduction, pending independent reconstruction.
The construction is on one unchanged original physical law. It removes
the receiver-dependence circularity in SRG by preserving a fixed first
cohort. It does not improve the coefficient one in ZTD or establish the
unrestricted Holder theorem. All entropy bounds here are ordinary-law;
complete non-A clock conditioning is not added.

## TCP1. Preserve the first channel exactly

Fix an actual bounded-jump stable law Q and a compact finite channel
`q0 Gamma0(w)dw`, selected from its actual jumps by the probabilities

    p0_t(w)=q0 Gamma0(w)|w|^(d+sigma)/k_t(w).

Assume Gamma0 is bounded near zero, as in the existing compact/Gaussian
source construction. Its selected count N0, weight W0=2^(-N0), whole
population mu0=E[(2-W0)delta_Z]dt, and a fixed retained source S0 are
already specified. The source may have a fixed transverse endpoint
acceptance chi0; it need not be all-mark. Let n0,h be its actual recent
cohort, either rectangular or exponentially discounted. Its endpoint
acceptance and all other fixed restrictions remain unchanged.

Choose R1>0 so small that p0_t(w)<=1/2 uniformly for |w|<R1. This is
possible because Gamma0 is bounded there and k_t>=lambda. Choose an SRG
singular receiver Gamma1 supported in that ball, and q1>0 so small that

    p1_t(w)=q1 Gamma1(w)|w|^(d+sigma)/k_t(w)<=1/2.

Then p0+p1<=1 everywhere (p1 vanishes outside the smaller ball). At
each actual original jump, assign an independent fresh categorical
label with probabilities p0, p1, and 1-p0-p1. The labels are independent
over the original jump set conditional on the original path/control.

The marginal label-0 indicators are exactly the original independent
Bernoulli variables of probabilities p0. Thus the joint law of the
original path, N0, W0, mu0, S0 and n0,h is EXACTLY unchanged by the
choice of Gamma1. This is stronger than a comparison by equivalent laws.

Each channel has predictable compensator q_i Gamma_i(w)dw dt. Since
both are finite, all selected labels are well-defined even though the
original jump set is infinite. The channel-1 count N1 and W1=2^(-N1)
have the same fresh-thinning identities as LRC/SRG. Mutual independence
of N0 and N1 conditional on the original path is NOT asserted: the
categorical labels are disjoint at each jump. Only their exact marginals
are needed below.

## TCP2. Sum the actual populations

Let S be the fixed physical carrier of S0. Retain ALL channel-1 births
whose base belongs to S, with their own weight W1, and let S1 be that
receiving source. Define

    mu=mu0+mu1,       mu1=E[(2-W1)delta_Z]dt,
    n_h=n0,h+n1,h,    S_rec=S0+S1.

The whole positive source is the sum of the two whole (unmasked)
receiving sources. All populations follow the exact original physical
paths after each birth. No new velocity increment or changed row is
introduced. In measure order,

    rho<=mu_i<=2rho,       2rho<=mu<=4rho,
    mu<=3mu0,             h n_h<=mu.                  (TCP1)

For the recent cap, each channel's total retained birth weight is at
most `1-W_i<=1`, and the exponential multiplier, if used, is at most one.
Each recent spacetime mass is at most its total source mass, hence at
most one for an exponential cohort on [0,T]; the rectangular version
has the same bound by Fubini. The physical old/recent balance is the
sum of the two exact component balances. Conditional row differences
of the weighted components are retained, as in RDG.

## TCP3. Entropy divergence of the first component survives

Fix the rational velocity observation and exact physical base, and
write D0(h)=integral n0,h log(n0,h/mu0). Let D(h) be the corresponding
raw relative entropy of n_h with respect to mu. All measures can be
represented as densities against their common sum; no phase density
with respect to Lebesgue measure is required.

For nonnegative a,b, `(a+b)log(a+b)>=a log a+b log b`. Therefore

    D(n0+n1 || mu)>=D(n0 || mu)+D(n1 || mu).

The second term is at least `-mass(mu)/euler`. By mu<=3mu0, the first
term is at least D0(h)-log(3)mass(n0,h). Hence

    D(h)>=D0(h)-log(3)-4T/euler.                       (TCP2)

The same inequality is valid after every common observation. Thus if
the FIXED original channel has D0(h)->infinity, the two-channel cohort
has D(h)->infinity, independently of Gamma1. This prevents the new
receiver from slowing down the divergence used in this comparison.

## TCP4. The second component pays both source logarithms

Suppose S0 and S1 have compact increments, and retain the fixed rational
velocity observation p_R. Its bounded-shift moderation gives

    S_rec,R<=C_R (rho restricted to S)_R
                         <=C_R (mu restricted to S)_R. (TCP3)

For S0 this uses its fixed compact endpoint acceptance, not any
small-jump retention. For S1 it uses only integrability and compact
support of Gamma1, so Gamma1 may be singular at zero.

The recent numerator satisfies n_h>=n1,h. Since mu<=4rho, all SRG
inverse moments for n1,h/rho transfer to n_h/mu with a fixed factor.
SRG's source-probability logarithmic Jensen calculation now applies
to the ENTIRE source S_rec, not merely S1. For a general gauge scriptL,

    sup_e integral S_rec,R,e log_-(n_h,e/mu_e)
              <=L_rec log scriptL(z_h)+C,             (TCP4)

where L_rec=mass(S_rec)>0, z_h/scriptL(z_h)=K/h, and e denotes common
spatial Gaussian smoothing, including zero. Source integrals are on a
fixed interior source band; h is below its left endpoint.

For the exponential recent cohort, use the pathwise inequality

    n1,h^exp >= e^(-1) n1,h^rect,

obtained by retaining births in the last h units of time. Thus TCP4
holds with only an additional constant L_rec. No comparison between
the two source laws or their conditional rows is assumed.

## TCP5. Choose the gauge using only the already fixed first component

Assume D0(h)->infinity as h decreases to zero. Add a fixed constant C0
large enough that D0(h)+C0>=1 throughout the small-h range, and set

    g(h)=inf_(0<u<=h) [D0(u)+C0].                     (TCP5)

Then g is finite, is nonincreasing as h increases, tends to infinity,
and satisfies g(h)<=D0(h)+C0. It is determined by the FIRST channel,
whose joint law was frozen before Gamma1 was chosen.

Use SRG5 to choose the second receiver with

    log scriptL(z_h)=o(g(h)).                         (TCP6)

The construction is not self-referential: changing Gamma1 does not
change D0 or g by TCP1. The source mass L_rec and the constants in TCP4
are fixed numbers after the receiver is chosen. Consequently

    sup_e integral S_rec,R,e log_-(n_h,e/mu_e)
                                        =o(D0(h))=o(D(h)). (TCP7)

The second equality denotes the valid upper comparison `o(D0)=o(D)`
in view of TCP2, not an assertion that D0 and D have the same order.
The source negative logarithm is negligible compared with the actual
two-channel entropy divergence, while the unmarked physical law and
the original component are exactly preserved.

## TCP6. Why this is still not the missing contraction

The negative source logarithm was a possible additional cost in the
physical entropy balance. TCP7 makes that cost subleading for an
unlabeled two-channel cohort. It does not change the discounted death
term. Exact terminal differentiation still returns that term with
coefficient ONE, just as in ZTD.

If the remaining source/endpoint/collision terms of the ordinary-law
gate are paid at o(D(h)) scale, the physical balance therefore yields
`h P(h,*)=(1+o(1))D(h)`, rather than the strict upper factor kappa<1
needed for a contradiction. This is a conditional interpretation of
TCP7, not a new bound on the spatial current.

The full non-A clock is a further issue. Revealing it together with
the whole physical path can identify the selected A events, destroying
the conditional fresh-seed product used in LRC/SRG. The estimate TCP7
has not been proved after that label is revealed. A moving-future-clock
entropy formulation would need its own exact label-deletion and
survival terms before this ordinary-law source estimate could be used
there. No nonlinear average of labeled currents is equated with the
unlabeled current.

The concrete gain is a SAME ORIGINAL LAW construction with an unchanged
divergent component and negligible total receiving-source logarithm.
The remaining obligation is still a strict signed spatial-current or
entropy loss estimate; it cannot be replaced by the smallness of the
source term alone.

## Review scope

Inputs are the frozen original-channel divergence (when assumed), LRC's
actual thinning formulas, and SRG's general-gauge inverse moment bound.
The source and entropy comparisons are written here. This is an
auxiliary conditional reduction, not a complete proof of the target.
