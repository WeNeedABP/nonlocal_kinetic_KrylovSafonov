# The actual short-slab limit with the full stable tail

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: auxiliary extension; independent audit requested.

This extends ASL and SLC to the entire original stable row when
1<sigma<2. It uses a genuine p-th moment, 1<p<sigma, and a direct
two-path martingale interaction instead of a global second moment.
It does not assume that a limiting velocity graph survives.

## FSL1. Actual law and one distinguished source

Use FRC6's positive-floor LMT construction from an ACTUAL original
law with the entire increment-even stable upper row. At the chosen
deterministic graph time s assume a nonatomic spatial law, a finite
first position moment and a finite p velocity moment, 1<p<sigma.
Restart the source age at zero and retain ASL's fixed ell, C, M_0,
D(theta), genuine even annulus Gamma and distinguished time vartheta.
In particular ASL2's time/mark distribution is unchanged and is
independent of the initial phase. The original selected post-source
future is retained.

Remove only the distinguished velocity jump. Its remainder is a
true martingale with the original full predictable row. The conditional
stable maximal-tail estimate and layer cake give

    E_Q sup_(theta<=ell)
      |V_(s+h theta)-V_s-W 1_(vartheta<=theta)|^p
                                                  <=C h^(p/sigma),
    E_Q sup_theta |X_(s+h theta)-X_s|^p
                                                  <=C h^p.       (FSL1)

The second constant contains the paid initial p moment and bounded
annular mark. These estimates do not use independence of the original
future increments, and they do not use a finite second moment.

The same explicit limiting phase measure therefore holds:

    nubar_theta=D(theta)mu_s
              +lambda_0(e^theta-1)(mu_s *_v Gamma).   (FSL2)

Its mass and momentum are M_0 rho_s and M_0 j_s. Its second moment
is not asserted to be globally finite. The nonmonokinetic conclusion
of ASL6 is unchanged.

## FSL2. Uniform cumulative convergence

Let omega(delta)=sup_x rho_s([x-delta,x+delta]). It tends to zero.
The mass CDF error is bounded by

    C[omega(delta)+(h/delta)^p].                      (FSL3)

For momentum, use the exact true-martingale cancellation against the
INITIAL position indicator, followed by Holder on the changed
indicator. Its error is bounded by

    C[omega(delta)+(h/delta)^p]^(1-1/p).              (FSL4)

For compact Lipschitz eta the compact-entropy CDF error is bounded by

    C_eta[h^(1/sigma)+omega(delta)+(h/delta)^p].       (FSL5)

These bounds are uniform in theta and x. Taking delta=sqrt(h) gives
the same limiting raw moment curve and the same stretched chart as
ASL12 and ASL18. The limiting compact entropy is exactly ASL22.

The initial momentum CDF composed with the monotone inverse g now
has derivative u_s(g)r in Lp, because

    integral |u_s(g)r|^p dy_2
                          <=M_0^(1-p) E|V_s|^p.      (FSL6)

Thus the explicit normalized clock and compact-entropy limits have
the W1p regularity paid abstractly by FWS. Their first-Jacobian
identity retains the full velocity mixture, with partial_1 Theta=1.

## FSL3. Direct pair interaction pays the global quadratic pressure

Take two independent actual Q_h paths and write

    D_t=X'_t-X_t,       W_t=V'_t-V_t.

Then D'=W, and W is a true martingale with integrable path supremum.
For a Gaussian cumulative Phi_e, the stopped product identity gives

    E[W_t Phi_e(D_t)-W_s Phi_e(D_s)]
                         =E int_s^t W_r^2 phi_e(D_r)dr.          (FSL7)

To justify this without a global second moment, localize the
stochastic integral of the bounded predictable integrand Phi_e(D).
The left endpoints are dominated by an integrable multiple of
sup|W|. The nonnegative drift and Fatou first prove integrability;
the same endpoint domination and monotone convergence then give
the equality. This is the actual pair version of FRC's bounded-
primitive identity. No infinite spatial flux is subtracted.

Spatially convolve the three moment measures by a common Gaussian
of scale epsilon. Their nonnegative determinant has the pair form

    integral_R pi_epsilon(t,x)dx
      =(M_0^2/2) E[W_t^2 phi_(sqrt(2)epsilon)(D_t)].   (FSL8)

Tonelli interprets the nonnegative expression even before finiteness
is known. Equation FSL7 proves its time integral finite. Locally the
moment measures and their Gaussian convolutions are legitimate:
FRC6 bounds the time-collapsed P measure by a constant times dx,
and a Gaussian is integrable and has a bounded spatial primitive. The argument does
not assert an infinite-space integral of P itself.

Let

    I_epsilon(t)=M_0^2 E[V'_t
                       Phi_(sqrt(2)epsilon)(X'_t-X_t)].

This is finite by the first moment. Symmetry of the independent pair
and the identity Phi(z)+Phi(-z)=1 give

    I_epsilon(t)-I_epsilon(s)
      =(M_0^2/2) E[W_t Phi_(sqrt(2)epsilon)(D_t)
                         -W_s Phi_(sqrt(2)epsilon)(D_s)]
      =int_s^t int pi_epsilon.                       (FSL9)

The mean velocity term in this symmetrization is constant, since
the actual velocity is a true martingale.

## FSL4. Uniform smallness of that pressure

Conditional martingality against the INITIAL pair position gives

    I_epsilon(t)-I_epsilon(s)
       =M_0^2 E[V'_t(Phi_(sqrt(2)epsilon)(D_t)
                              -Phi_(sqrt(2)epsilon)(D_s))].      (FSL10)

Use ASL15's perturbation bound, uniform over epsilon. On
|D_s|<=delta, Holder and nonatomicity bound the contribution by
C omega(delta)^(1-1/p). On the complement, with d=D_t-D_s,
Holder gives a factor

    [E min(1,C|d|/delta)^(p')]^(1/p'),
    p'=p/(p-1)>p.

Since 0<=min(1,z)<=1, its p'-th power is at most its p-th power.
FSL1 therefore pays this term by C(h/delta)^(p-1). Consequently

    sup_(epsilon>0,t in slab)|I_epsilon(t)-I_epsilon(s)|
       <=C[omega(delta)^(1-1/p)+(h/delta)^(p-1)].      (FSL11)

Take delta=sqrt(h). Together with FSL9 this proves

    lim_(h->0) sup_(epsilon>0)
        int_s^(s+ell h) int_R pi_epsilon dt dx=0.      (FSL12)

This is a global pair-interaction conclusion, although global
second velocity moments can be infinite. As in ASL, remove common
time observation at fixed h before using this spatially uniform
bound. No arbitrary simultaneous observation diagonal is asserted.

## FSL5. The same explicit whole current and work survive

On a compact threshold strip, the original full-tail vertical current
has total mass O(h) by FRC13. The identity horizontal contribution
is O(h) by the uniform first moment. The exact symmetric moment-
Hessian contribution is bounded by C_L times FSL12 and tends to zero.
The remaining stretched mass current is therefore exactly SLC6,
with its full mixture and its true signed source SLC7.

The full-tail W1p compactness and whole-product passage from FWS
identify the entire compact entropy work with SLC11 after the same
smooth interior localization. In particular that work need not vanish.
Every original large velocity mark is retained; only the threshold
test is compact. This is an extension in tail scope, not a new sign
or source-cohort normality theorem.

## Scope and provenance

- ASL `44fd5c2d48911aaaf868987600c79254f59fb42c` and SLC
  `489d2047f867c34d09a70e25e4e7197bb3b71ae0` provide the exact
  restarted actual-law and limit geometry. Their original bodies
  retain their bounded-jump scopes.
- FRC `f4c49150c1bf1fc194388b05cb0734cc6911ab0a` supplies the actual
  full-tail moment/hinge/current interfaces.
- FWS `300bc6159b89d46cab21e688a5d8f4e85db19892`, independently
  audited in `entropy_audit_full_tail_short_slab_sobolev.md`,
  `07a56b43eeacd5c74287281ec18c6f8363bf0a6a`, pays the W1p
  normalized-clock and whole-work limits.
- The bounded-primitive pair mechanism is inherited from the actual
  WCP/LVM/FRC programme. The new use is the uniform small-h pressure
  removal in this explicit source-tilted family.

The sigma<=1 first-moment framework, limiting graph closure,
asymmetric born-only pressure, and the unrestricted target are not
resolved by this note.
