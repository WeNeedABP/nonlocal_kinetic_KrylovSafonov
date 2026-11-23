# Independent audit of the forecast-lattice variance extension

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Exact candidate read completely:
`../notes/communication_forecast_lattice_reset_variance_extension.md`,
Git blob `cfd7a2bbbb082537121dc549696cce87de1baf5b`.
The complete frozen construction in
`../notes/root_forecast_lattice_velocity_reset_spatial_separation.md`,
Git blob `e326bd2fcc586280832b0e76adc77fe2ed87ba92`, was also read and its
needed path/tube identities reconstructed independently here.

**Verdict: NO_GAP_FOUND in the stated finite-hybrid countertest for every
fixed 0<sigma<3/2.** This is a review of the written argument, not formal
verification. It establishes no original native source or genuine contact
premise, and does not refute the kinetic classical Hölder target.

## 1. The actual recurrence and its initial exceptions

The reset definition gives, literally,

    X_j=Y_(j-1)+I_j,
    Delta V_(j-)=Y_(j-1)-X_(j-1)+Delta(J_j-J_(j-1)).

Adding these and substituting X_(j-1)=Y_(j-2)+I_(j-1) proves L2 for
j>=2. The coefficient combination 2Y_(j-1)-Y_(j-2) has the original
offset a, since 2a-a=a. It is therefore an actual point of the same
lattice even when a=1/2.

At j=1 the substitution would require the initial X_0 to be on that
offset lattice; it is not for a=1/2. The candidate correctly pays BOTH
initial resets separately by r^2/4 each. No erroneous recurrence at
j=1 enters its improved estimate.

## 2. Conditional variance and the residual law

Unbiased rounding between l and l+L has variance
(B-l)(l+L-B). If the distance to the nearer endpoint is d, this is
d(L-d)<=Ld. When B equals a lattice point plus R, its lattice distance
is at most min(|R|,L/2), proving L3 after division by Delta^2.
This uses no independence between R_j and the already selected Y's.
The fresh rounding randomizer still gives conditional mean zero for
the actual velocity reset.

The two original stable intervals are independent, and integration by
parts gives the exact weights

    -(Delta-u),       2Delta-u.

Their sigma powers integrate to

    Delta^(sigma+1)/(sigma+1)
       +[(2Delta)^(sigma+1)-Delta^(sigma+1)]/(sigma+1)
       =(2Delta)^(sigma+1)/(sigma+1).

This verifies the stated characteristic exponent and the scale
Delta^(1+1/sigma). Adjacent R_j share one interval, but neither the
layer-cake estimate nor summation of their expectations needs independence.

## 3. The three moment regimes and all parameter inequalities

Integrating min(1,(a/u)^sigma) from zero to L gives, when L/a grows,
the three quantities a^sigma L^(1-sigma), a[1+log(L/a)], and a for
sigma<1, sigma=1, and sigma>1. The use of the truncated first moment
is essential in the first two cases and is correctly retained.

The later-reset sum has prefactor N r/Delta=r/Delta^2. Consequently
the three products are exactly

    r^(2-sigma),    r[1+log(r/Delta)],
    r Delta^(1/sigma-1),

in addition to the first-two-reset cost O(r^2). This reconstructs L8.
For sigma<=1 every p>0 in L1 pays the variance. For sigma>1 the condition
p>1-1/sigma is necessary for this bound to vanish. The unchanged tube
argument requires 2p<b<1/sigma, so the joint open interval is nonempty
precisely for sigma<3/2 in this regime. The example sigma=4/3,
p=19/60, b=7/10 gives all three advertised exponents 1/15.

All reset increments are bounded by r, so finite-sum integrability is
available before Doob is used. The stable noise itself need not have a
second moment. The L2 maximal conclusion concerns only the additional
reset martingale and the path difference.

## 4. Same-clock spatial separation survives unchanged

For t=t_j+theta Delta, the exact position formula is

    X_t=(1-theta)Y_(j-1)+theta Y_j
                   +(1-theta)I_j+I_(j,t).

The preceding/current interval maximal stable estimates give the stated
error C Delta eta^(-sigma) for EACH observation time. Integrating this
bound over ordinary time does not multiply it by N. On the bounded-
velocity event the integer slope has size at most (R+1)/r.

Two offset tubes can intersect only if
dist(theta m-1/2,Z)<=4e/L for a nonzero integer |m|<=2K. Each such
phase set has measure 8e/L, and at most 4K integers occur. This proves
the time-phase cost C_R eta/r^2. The velocity exclusion changes only by
replacing the old crude variance with Q_Delta. Thus every error in L11
vanishes for fixed R under L1; then R tends to infinity.

The two deterministic carrying sets are disjoint off these bad phases,
and each carries mass tending to one. Their common mass and quadratic
overlap therefore vanish. The tube volume also tends to zero, while the
untouched constant-reference spatial density is uniformly bounded away
from initial time. The stated total-variation separation from reference
follows after first discarding an arbitrarily short initial interval.
Calendar time has not been erased at any step.

## 5. Scope

The same original constant stable noise is used in both constructions,
but the auxiliary reset rule explicitly depends on the color offset.
No color-blind reset kernel, native complementary field, full original
source, or contact geometry is manufactured by this review. The order
3/2 is the endpoint of this particular exponent ledger; no sharpness
claim at or above that value is supported.

The result does rule out deriving same-time spatial overlap from ONLY
continuous positions, vanishing total mean-zero velocity-reset variance,
and strong coupling to the same constant stable reference. Any use of
VCR35-contact must retain its additional genuine contact and native-source
information.
