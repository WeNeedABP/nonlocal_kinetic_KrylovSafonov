# Full-mark bounded-source variations with uniform likelihood integrability

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved changes of law, scalar-target uniqueness, uniform annular
approximation, and exact first variation; independent audit requested.
These variations preserve the limiting common label through uniformly
integrable densities. The likelihood estimates alone do not imply the
sharp O(alpha) enriched cost or scalar closure. SMS separately proves
sharp-cost stability for sufficiently small variations of the SPECIAL
signed-margin TRC baseline.

Inputs: BSP, `geometry_bounded_source_scalar_potential_limits.md`, and
the actual tagged baseline laws constructed in corrected TRC/GCV. Only
the jump characteristics of those laws are used below. No arbitrary-law
semimartingale decomposition of the continuous profile U_alpha is assumed.

## FME1. A general finite-energy perturbation lemma

Let P be any actual law on [0,T] with velocity jump measure N, predictable
increment-even compensator q_t(w)nu(dw)dt, and

    0<l<=q<=L<infinity.

The filtration may retain a tag, old controls, and auxiliary randomness.
Assume V has no continuous martingale part, its even stable truncation
drift is zero, and X'=V, as in the existing actual-law class. Let f_t(w)
be predictable and even, with deterministic bounds

    |f|<=K_infinity,
    integral_0^T integral |f|^2 nu(dw)dt<=K_2           (FME1)

on every path. Choose |epsilon| K_infinity<=l/2 and put

    r=1+epsilon f/q,       q_new=q+epsilon f.

Thus 1/2<=r<=3/2, and q_new stays in the fixed structural interval
[l/2,L+l/2]. The compensated log-likelihood is well defined by

    log Z_T=integral log r (N-q nu dt)
                      +integral (log r-r+1)q nu dt.    (FME2)

The first integral is square integrable, and the second absolutely
integrable, because both |log r|^2 and |log r-r+1| are bounded by a
constant times |r-1|^2 on [1/2,3/2]. Equivalently Z is the stochastic
exponential of integral (r-1)(N-q nu dt). It is strictly positive.

For EVERY fixed real a outside (0,1), the exponential power identity and
Taylor's theorem give

    E_P Z_T^a <= exp(C_a epsilon^2 K_2/l).              (FME3)

Here C_a is finite and depends only on a and the fixed ratio interval.
Indeed, for finite-annulus or stopped approximants,

    Z^a=Ecal(integral(r^a-1)(N-q nu dt))
             exp(integral[r^a-1-a(r-1)]q nu dt),

the first factor is a positive local martingale with expectation at
most one, and the second is bounded by the right side of FME3. The same
bound holds after localization because its compensator is bounded
pathwise. Taking any a>1 yields uniform integrability; the compensated
logarithms converge as the annuli exhaust all nonzero marks, so the
limit has E_P Z_T=1. Fatou proves FME3 for positive and negative powers.
The same argument conditionally on the initial sigma field gives

    E_P[Z_T|F_0]=1.                                   (FME4)

Therefore dQ=Z_T dP is an ACTUAL probability law with the same initial
tagged distribution. Jump Girsanov changes its compensator to q_new.
There is no added truncation drift: on every symmetric annulus,
integral w epsilon f_t(w)nu(dw)=0 by evenness. This remains the zero
truncation drift in the full-mark limit. X'=V is a path property.

For every p>1,

    E_P (dQ/dP)^p <=exp(C_p epsilon^2 K_2/l),
    E_Q (dP/dQ)^p=E_P Z_T^(1-p)
                              <=exp(C_(1-p) epsilon^2 K_2/l). (FME5)

In particular P and Q are equivalent. Their two relative entropies
also satisfy a bound C epsilon^2 K_2/l. The forward identity is

    H(Q|P)=E_Q integral q[r log r-r+1]nu dt;            (FME6)

the integrand is at most C q(r-1)^2. The reverse identity uses
q[-log r+r-1], with expectation under P, and the same bound.

This change may change an old selected-jump marking as well as physical
rates. No fixed receiver channel is needed for the label-transfer
argument below. If preserving a fixed finite channel is useful, apply
the same likelihood only to its unselected complement, provided that
complement has a fixed positive lower margin; replace q in FME1--6 by
that complement's density.

## FME2. Bounded sources meet the hypotheses uniformly

For a smooth spatial source |g|<=1, let phi_g be BSP's scalar backward
potential and put

    f_t(w)=D_w phi_g(t,X_t,V_(t-)).                    (FME7)

Tag-dependent choices of source are permitted. Predictable versions
are used, and f is even in w. BSP6 and BSP9 give fixed K_infinity and
K_2 depending only on T,d,sigma,m. Hence FME3--6 are uniform in the
source's frequency and derivative norms, in alpha, and in every
admissible reference law. In particular g may depend on alpha.

For a smooth fixed g, its potential is a classical TEST. This statement
does not concern the regularity of U_alpha. The likelihood construction
itself only requires predictable f and FME1; it remains valid for the
potential of a merely bounded Borel source whenever one chooses its
Borel phase-continuous version. No test-generator identity for that
nonsmooth potential is needed in this extension.

## FME3. Joint weak limits preserve the same label without sharp cost

Let P_alpha be a fixed TRC baseline sequence converging on the physical
tagged path space to P_0. Its label from ULC satisfies

    I=chi(t,X_t) for dt times P_0-almost every point.

Choose arbitrary bounded smooth sources g_alpha and form Q_alpha by
FME7 with one fixed allowed epsilon. Uniform structural bounds give
tightness. Every joint subsequential limit P_0,Q_0 satisfies

    Q_0 equivalent to P_0,                            (FME8)

with the same Lp bounds as FME5 after projection to physical paths.

For completeness, for any nonnegative bounded continuous H on path
space, Holder gives

    integral H dQ_alpha <=A_p (integral H^(p')dP_alpha)^(1/p').

Pass to the weak limit and extend this inequality from continuous H by
regular approximation. It implies Q_0<<P_0 and an Lp density of norm
at most A_p. The reverse inequality follows from the second line of
FME5, giving P_0<<Q_0. No closedness of the Borel label event is needed:
the event integral_0^T 1_(I!=chi(t,X_t))dt=0 has P_0 probability one,
and equivalence transfers it directly to Q_0.

This also has a quantitative classifier form. Add an independent
Gaussian observation without changing Z. For any deterministic
prelimit classifier with error R under P_alpha, Holder gives error
at most A_p R^(1-1/p) under Q_alpha. Thus the original deterministic
OLU classifiers still converge to the SAME chi along ULC's extraction,
although their numerical error exponent can deteriorate.

FME8 alone does NOT give O(alpha) curvature, field-source, or receiver
costs under Q_alpha. Holder alone replaces alpha by a fractional power, and
BCL gives a concrete failure even when the baseline compensator has
strong exponential bounds. The present conclusion is equivalence and
label preservation, with no sharp-cost assertion from these likelihood
bounds. The separate SMS argument re-proves sharp costs under the new
law when the reference is TRC and the perturbation preserves its signed
source margin; it does not contradict this general limitation.

## FME4. Scalar targets are actual and weakly unique without a Lipschitz row

Take reference q=m and a fixed deterministic Borel source potential,
and consider

    q^g(t,x,v,w)=m+epsilon D_w phi_g(t,x,v).             (FME9)

The scalar kinetic law and FME1 construct an actual solution for every
initial tagged phase distribution. Weak uniqueness on PHYSICAL tagged
path space follows by reversing the likelihood. For any other solution
with row FME9, the inverse ratio m/q^g satisfies the same deterministic
square-energy and bounded-ratio conditions. Its inverse change of law
therefore produces the scalar kinetic law with the same initial law.
That law is unique: V has the fixed scalar Levy characteristics and
independent increments, and X is its time integral. The inverse density
is the reciprocal of the same canonical full-jump likelihood, defined
as the limit of its annular formulas. Tilting the uniquely determined
scalar law back recovers the same physical law.

The argument asserts no uniqueness of unused auxiliary randomness or
history variables. It requires no spatial Lipschitz bound for q^g.

## FME5. The variation's OWN annular approximation is uniform in total variation

Let E_(delta,R)={delta<|w|<R}. Starting from the SAME reference P,
construct Q^g using epsilon f and Q_E^g using epsilon f 1_E. The two
likelihoods are equivalent and differ only on E's complement. Direct
subtraction of their logarithms, or the entropy identity FME6, yields

    H(Q^g|Q_E^g)<=C epsilon^2
                sup_path integral_(E^c) |f|^2 nu dt
      <=C_T epsilon^2(delta^sigma+R^(-sigma)).         (FME10)

The same bound holds for the reverse entropy. Pinsker's inequality
(or its elementary binary entropy proof applied to every event) gives,
with total variation defined as sup_A|Q(A)-Q_E(A)|,

    ||Q^g-Q_E^g||_TV
           <=C_T |epsilon|(delta^(sigma/2)+R^(-sigma/2)). (FME11)

This is uniform over ALL bounded source choices, with no precompactness
or phase derivative assumption. It holds for general reference rows
when both laws are the explicit changes from that same reference. For
the scalar reference it also compares the unique full target FME9
with its unique scalar-annular truncation.

This is NOT the FPS approximation which replaces q_ref by m on a
growing annulus. Here the unchanged reference row is present on BOTH
sides of the comparison; only the finite-energy perturbation f is
truncated. Replacing q_ref by m leaves the order-zero coefficient
q_ref-m, whose absolute D_w phi tail remains critical by BSP14.

## FME6. The exact local residual response includes a law-response term

Fix one smooth source g, reference P with row q, and f=D_w phi_g. Let

    F_g=integral g-phi_g(0,Z0),
    B_g=(1/2)integral (q-m)f nu dt,
    M_g=integral Delta_w phi_g (N-q nu dt),
    H_g=integral (f/q)(N-q nu dt).

The smooth kinetic test formula gives

    F_g=M_g+B_g.                                     (FME12)

BSP's uniform FIRST-increment square energy implies E M_g^2<=C_T.
Since |F_g|<=2T, it follows that E B_g^2<=C_T uniformly in the source.
This signed integrated drift bound does not control integral |(q-m)f|.

The stochastic exponential is differentiable at epsilon=0 in L2:

    (Z_epsilon-1)/epsilon --->H_g.

One direct proof uses dZ=epsilon Z_- dH_g and the deterministic
quadratic-variation bound from FME1; isometry and Gronwall first give
E|Z_epsilon-1|^2=O(epsilon^2), then an O(epsilon^4) squared remainder
after subtracting epsilon H_g. Therefore

    d/d epsilon E_(Q_epsilon)F_g |_(epsilon=0)
       =E_P(F_g H_g)
       =(1/2)E_P integral f^2 nu dt +E_P(B_g H_g).     (FME13)

For the martingale term, cross-isometry and evenness give
integral Delta_w phi_g f nu=(1/2)integral f^2 nu. The last covariance
in FME13 records how the OLD residual drift responds to changing the
whole law. It has no fixed sign and cannot be discarded. Its available
Cauchy bound is of order (E integral f^2)^(1/2), whereas the positive
Gram term is of order E integral f^2.

At the scalar reference q=m, B_g=0 and the stronger exact identity is

    E_(Q_epsilon)F_g
                  =(epsilon/2)E_(Q_epsilon)integral f^2 nu dt. (FME14)

This is useful scalar target geometry. BSP15/BSP6 nevertheless allow
that Gram to degenerate along bounded-source sequences. Around the
sharp baseline, FME13 retains the extra law-response term; FME14 does
not carry over.

## FME7. Precise variational interface

Bounded-source full-mark perturbations now give an actual family with
uniform two-sided Lp densities and entropy, a common limiting label,
weak uniqueness around the scalar reference, and uniform total-variation
approximation by their OWN finite-annulus truncations. A finite or
alpha-dependent bounded-source choice does not consume derivative-norm
budgets in these statements. For small variations of the signed-margin
TRC baseline, SMS additionally gives uniform sharp enriched costs by a
direct supermartingale argument, beyond the likelihood estimates here.

They do not establish uniform scalarization of the baseline. The two
remaining distinctions are explicit: baseline-to-scalar replacement
has the unpaid absolute small-mark term of BSP16, and variation around
the baseline has the signed covariance in FME13. Neither is removed by
uniform likelihood integrability. The scalar Gram can also tend to
zero. No unrestricted Holder conclusion is inferred.

Related files: BSP as above; ULC,
`geometry_universal_label_and_fixed_cost_approximation.md`; BCL,
`geometry_bounded_compensator_likelihood_loss.md`; FPS,
`geometry_finite_probe_scalarization_from_annular_stability.md`; SMS,
`geometry_signed_margin_stable_variations.md`.
