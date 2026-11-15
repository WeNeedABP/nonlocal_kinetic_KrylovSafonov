# Full common product receivers preserve the Shannon source obstruction

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **PCR**, version 1.
Status: proved auxiliary extension of MSN; written audit requested.
No native old-source low-work family or classical target counterexample
is claimed.

The many-satellite obstruction is not restricted to point masses in the
observed coordinate. It persists after EVERY fixed common Student
receiver, including a fixed endpoint-ground tilt and an independent
Gaussian observation. The spatial centers can carry a pure, exactly
readable color at the frozen source time. Equal positive source masses
of both colors can also be retained. These facts still do not supply
the synchronized future field and physical-work assumptions of the
actual research problem.

## 1. A common-receiver theorem

Fix d>=1 and reference stable order 0<beta<2. Write p_a=p_a^beta and
K_a=int_a^infinity p_t dt/t. Let rho be a probability density satisfying

    rho(z)<=C_rho(1+|z|)^(-d-gamma),      gamma>0.       (PCR1)

No smallness, compact support, or finite first moment is required.
At age one put

    p_tilde=p_1*rho,          K_tilde=K_1*rho,
    eta=min(beta,gamma)>0.                              (PCR2)

For finite colored center measures alpha_i, define the actual observed
priors and source by

    mu_i=rho*alpha_i,        beta_i=rho*b_i.              (PCR3)

The Shannon face is always computed with the ORIGINAL reference
kernels K_1,p_1 acting on these priors. Associativity gives

    K_1*mu_i=K_tilde*alpha_i,
    p_1*mu_i=p_tilde*alpha_i.                            (PCR4)

There exist finite compactly supported positive center priors alpha_0,
alpha_1 and a positive center source b=(b_0,b_1) such that the literal
source derivative is strictly negative. One may arrange all of:

- b_0(1)=b_1(1)>0;
- alpha_0(1)=alpha_1(1)>0;
- the finite spatial supports of the two center colors are disjoint;
- every source center is already present in its own color prior.

In particular, a Borel function of the center coordinate alone reads
the color exactly. The observed priors in PCR3 have the full receiving
tails; they are not claimed to be compactly supported.

## 2. The convolved kernels satisfy every estimate used by MSN

The inherited critical comparison and the receiver's positive compact
mass give

    c_r(1+|x|)^(-d)<=K_tilde(x)<=C_r(1+|x|)^(-d).       (PCR5)

For the lower bound choose a fixed R_0 with
int_(|z|<=R_0)rho(z)dz>=1/2 and integrate the lower critical estimate
on that ball. For the upper bound let R=|x|>=2 and split at
|x-z|=R/2. On the outer region K_1(x-z)<=C R^-d, which integrates
against the probability rho. On the inner region |z|>=R/2, so

    int_(|x-z|<R/2) K_1(x-z)rho(z)dz
      <=C R^(-d-gamma)int_(|u|<R/2)K_1(u)du
      <=C R^(-d-gamma)log(2+R)<=C_r R^-d.

Boundedness covers R<2. Thus the full receiving tail is paid,
including the logarithm caused by the critical kernel's infinite mass.

The standard two-region probability convolution bound gives

    p_tilde(x)<=C_r(1+|x|)^(-d-eta).                    (PCR6)

Indeed on |z|<=|x|/2 use the stable upper bound for p_1(x-z) and
integrate rho; on its complement use the receiver upper bound for
rho(z) and integrate p_1. Both kernels are bounded, so the origin
is harmless. Moreover p_tilde is a probability density and

    inf_(|x|<=1)p_tilde(x)>0.                          (PCR7)

For PCR7 integrate over the same compact receiver ball and use the
strictly positive minimum of p_1 on its enlarged compact ball.
Continuity of K_tilde and p_tilde follows from bounded uniformly
continuous reference kernels and probability convolution.

Equations PCR5--7 are exactly MSN1, with the positive tail exponent
eta in place of beta. The MSN Sections 1--5 proof used only those
estimates, finite measures, and source differentiation; it did not
use an exact stable characteristic exponent or a generator identity
at that stage. Applying that proof to K_tilde,p_tilde therefore gives
finite center priors and a negative source in PCR3. The same grid,
    L=m(log m)^2,       N=m^d,       satellite mass=L^-d,

works. Its negative debit is c(log m)^(-2d), whereas the positive
terms decay as a positive power of m with exponent min(eta,d), up
to logarithms. All constants may depend on the FIXED receiver;
the receiver itself is not varied to approach a point mass.

## 3. Spatially pure center colors by a finite perturbation

MSN initially places a small color-one atom at a center y already
occupied by color zero. Keep the finite strict counterexample fixed,
and shift only that color-one CENTER to y+h, with h nonzero and small.
No receiver is truncated or shifted differently within a given color
center; its entire common density rho is translated with that center.

The source derivative is continuous at h=0. To check this directly,
use the derivative formula with the convolved kernels. The source's
own positive color-zero atom supplies

    K_tilde_source/P<=1/m_source,
    K_tilde_source/P_0<=1/m_source.

All finite center priors have globally bounded color-potential ratios
by PCR5, uniformly for h in a fixed small compact ball. Thus the source
log term has a fixed bound against p_tilde_source. The same-cluster
rational terms have the displayed inverse-mass domination, and the
shifted face densities are bounded by one integrable polynomial tail
using PCR6 and the fixed finite set of center locations. Pointwise
continuity and dominated convergence prove the assertion.

The derivative therefore remains strictly negative for some sufficiently
small nonzero h. Choose h avoiding the finitely many color-zero centers.
The two center colors now have disjoint spatial supports. The original
color-zero source center remains occupied by its own prior atom.

Next take a sufficiently remote bit-reversed translated copy, including
its source, exactly as in MSN Section 6. The convolved critical bounds
PCR5 and probability-tail bounds PCR6 give that section's complete
derivative convergence without change. Choose the finite translation
to avoid the finitely many center coincidences as well. The resulting
source has one unit of each color, the prior has equal total color
masses, and both center colors remain spatially disjoint. This proves
all assertions in Section 1. The perturbation and translation are made
AFTER selecting a finite strict counterexample, not in place of one.

## 4. Exact full product-velocity realization at a frozen time

Take a fixed positive time lag tau>0, a fixed common Student velocity
receiver r_0(v), the native positive bounded Student ground g(v), and
an independent Gaussian Z with any fixed covariance (including the
zero-covariance limit). Let

    c_g=int g(v)r_0(v)dv>0,
    rho=Law(tau V+Z) under density g(v)r_0(v)/c_g.       (PCR8)

This rho is a probability density with a polynomial upper tail as in
PCR1. A dilation of a Student product has such a bound, and convolution
with a fixed Gaussian preserves it: split the Gaussian variable at
half the receiving distance and use its integrable exponential tail
on the other part. All receiving velocities remain in the measure.

For each chosen center prior define the actual frozen phase population

    M_i(dx,dv)=alpha_i(dx)r_0(v)dv.                     (PCR9)

Then for EVERY bounded measurable test phi,

    int g(v) E_Z[phi(x+tau v+Z)] M_i(dx,dv)
       =c_g int phi(S)(rho*alpha_i)(dS).               (PCR10)

The same identity holds for the product source b_i(dx)r_0(v)dv.
Thus the complete frozen endpoint-ground observation is exactly the
common-receiver experiment above, up to its fixed positive mass factor
c_g. Positive homogeneity preserves the negative source sign after
that factor is included.

By Section 3, I is exactly readable from the finite spatial coordinate
X of PCR9 and from the product source. V is independent of X and I
with the SAME full receiver in every cohort. A fixed Gaussian floor
is also allowed. This is a literal product-source calibration, not an
assertion that an arbitrary observed prior can be assigned such a
representation after the fact.

The measures PCR9 may be used as starting distributions for a full
constant-row kinetic stable law. The argument concerns their frozen
source derivative at that starting time. It does not produce a common
near-bit spatial field during a subsequent fixed old-source interval,
nor does it pay that field's original physical work. In particular,
the actual native first-birth and continuation constraints are absent.

## 5. Finite compensated Shannon intervals

Keep the receiver rho FIXED as the reference age a varies. Then

    partial_a(K_a*rho)=-(p_a*rho)/a.

Critical comparison, polynomial face tails, and the finite-center
posterior-ratio bounds are uniform on a compact positive age interval.
The source derivative is continuous there by the same domination used
above. Its negative value at age one therefore persists on a nonzero
interval [1,1+delta].

The actual observed priors rho*alpha_i have a logarithmic moment by
PCR1. NCD's signed critical-shift estimate makes the centered Shannon
discrimination finite; bounded color ratios convert the centered
quadratic or absolute-shift bound to the Shannon perspective. Thus
the exact SSN/MSN finite compensation identity remains legal for these
full-tail priors. Integrating their negative source derivative gives
a negative derivative of the finite compensated Shannon functional.

## Exact sources and limitation

- MSN version 1, `lag_many_light_satellites_make_the_shannon_source_negative_at_every_order.md`,
  blob `6c85c5498a6ccf7a064f6d43390b94508dceab8a`, Sections 1--7,
  reviewed directly before this extension.
- RKP critical bounds and SVS stable bounds are inherited exactly as
  pinned in MSN. No variable-coefficient heat-kernel estimate is used.
- NCD version 1,
  `lag_centered_discrimination_for_the_unconfined_critical_kernel.md`,
  blob `e4e6ca1c76dbb39b1dc7b9ac3211eaeaa1db77e0`, Sections 1--4,
  for finite centered shifts and the ordinary zero signed-mass integral.

The common-receiver robustness was identified by this worker after
the collaborative MSN argument. The balanced remote-copy construction
is inherited from MSN, while its spatial separation here is justified
by the displayed full-tail continuity argument. This closes a static
product-receiver variant of universal Shannon source monotonicity.
The unrestricted classical Holder problem and its genuine native
low-work implication remain open.
