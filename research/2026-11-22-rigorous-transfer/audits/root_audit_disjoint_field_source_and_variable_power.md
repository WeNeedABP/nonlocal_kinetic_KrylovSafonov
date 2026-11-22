# Root audit of the disjoint field source and variable-power clock

Date: 22 November 2026. Reviewer: `/root`.

**CANDIDATE_VERSIONS:**

- FPC35, `../notes/communication_disjoint_power_field_colors_and_complete_current.md`,
  Git blob **344dcc32223b4817dd9fc03417fe81426c4461f4**.
- VPC35, `../notes/communication_variable_power_field_entropy_clock.md`,
  Git blob **3f0a1192dfef109341957e59944a743e55322106**.
- PGC35, `../notes/contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
  Git blob **d51f6af0382a6a33828fdc439d07c9addbe04fd8**.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Full source reading and independent
algebraic reconstruction by the root agent. The field-color proposal came
from the root in discussion with the authors, so this is a separate
review of their written derivations, not a fresh-context or formally
independent verification. The root also reopened the full DCC35 source
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6` and CFR30 v2
`845f44e26787c284381c9983307fbe3cd764dceb` in this block.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the pooled cap implications,
actual product current, singular Euler source estimate, fixed-stage
Gaussian fine face, simultaneous power variation, and the stated
conditional integrating-factor conclusion. The current/copy premise
VPC11 is NOT proved or verified by this review. Neither a new proper-class
Holder estimate nor the unrestricted target follows from these notes.

**VERDICT: NO_GAP_FOUND in these explicitly scoped statements.**

## 1. The actual field pair and pooled resources

At every phase one cap is at the global maximum H. Consequently

    D=f0+f1-H=min(f0,f1),
    u0 u1=0,       ui=1-fi/H.

The inactive cap has Afi+delta Ji<=0 for every allowed row, since its
material derivative vanishes and its paired differences are nonpositive.
Thus the pooled source is C, rather than 2C:

    A D+delta(J0+J1)<=C.

The initial value of D is the OWN small height at either anchor. This is
why the bound has no H-sized wrong-color entrance. Signed Dynkin and
sum_i(Afi)_+<=C give the stated unscaled absolute generator and material
budgets. The same argument for the exact nonnegative potential

    1+exp(-beta H)-exp(-beta f0)-exp(-beta f1)
      =1-exp(-beta D)

pays both full exponential convex remainders on the whole pooled base.
No Euler weight is introduced in that unweighted argument.

## 2. Full product, not a fictitious bounded-row colored process

The color measure is literally eta_i=ui^k mu. Applying the conservative
base equation to the product wi phi_i gives

    wi Lq phi_i+phi_i Awi+Gamma_q(wi,phi_i).

The convex power chain rule has birth

    B_i=int[ui'^k-ui^k-k ui^(k-1)(ui'-ui)]q nu>=0.

Combining these terms BEFORE removing paired annuli gives exactly FPC15.
In particular the paired source reserve transforms as

    (k delta/H)ui^(k-1)phi_i J_fi
      =(k delta/2)ui^(k-1)phi_i int|delta_w^2 ui|nu(dw).

This checks the factor H and the factor one half. At an inactive source,
ui=0 and k>=4, the material/tangent terms vanish and the complete receiving
birth is nonnegative. The proof never asserts that q wi'/wi is even or
uniformly elliptic. Separate unbounded terms are not integrated after
discarding their compensating product.

At a fixed stage the colored supports and all field derivatives lie in
a fixed compact set. Positive Gaussian backprojections are finite and
smooth there. Bounded dual approximations followed by the paired product
limit are therefore legitimate. The constants in this justification may
depend on the stage; the source estimate in the next section does not.

## 3. Singular Euler source and its interpolation exponent

Write P=K mu, ai=K(ui^k mu), R=P^(1-2p)a0^p a1^p. The source loss uses
the actual first variation pR/ai. Conditional Jensen with exponent
(k-1)/k gives

    K(ui^(k-1)mu)<=P^(1/k) ai^(1-1/k).

After pairing with pR/ai, all resulting density exponents are
nonnegative when k>=1/p, and their sum is one. This proves the
width-independent FPC bound. For the sharper version let

    d=1/(kp),       theta_i=ai/P.

Since 0<=theta_i<=1,

    theta_i^(p-1/k) theta_j^p
       <=(theta0 theta1)^(p-1/k).

Holder against the measure P dy then gives

    S<=2kp(C/H) M^d E^(1-d),       M=int P.

The power d multiplies the scalar differential inequality, leaving
2C M^d/H after passing to E^d. This calculation is valid at k=1/p as
well: the transformed exponent is d=1 and the source is simply bounded.
It is not an estimate of the field-jump commutator.

## 4. Fine face and the order of limits

For the literal GCP fields, the closed positive supports are separated
at each fixed classical stage: simultaneous closure membership would
give F0+b<=K and F1+b<=K, contrary to the strict global sum gap. Compactness
on the finite time strip makes the separation uniform in time at that
stage. Passing to free kinetic coordinates preserves positive separation
on a fixed bounded time strip by uniform invertibility of the shear.

The nearest-support classifier has Gaussian error at most

    C M exp[-c d_*^2/lambda_max(Gamma)].

The observed Brier risk is bounded by this error. Cauchy--Schwarz first
controls the Hellinger affinity, and Holder then yields

    E<=M^(1-2p)(int sqrt(a0 a1))^(2p).

This gives FPC7 and VPC9. The proof uses neither a density for the
original base measure nor a separation uniform in alpha. If p tends
to zero only as a negative power of log(1/(T-t)), the exponential
Gaussian factor still defeats every power of T-t. This remains a
fixed-stage terminal argument; it cannot be transferred to a limiting
support set without the written order of limits.

## 5. The simultaneous power variation

Hold the actual prior, observation, and field ui fixed. Put q=c/p and
mi(q)=E_pi[ui^q], with the SAME output-conditioned base prior pi. Then

    partial_p[p log mi(c/p)]
       =log mi(q)-q mi'(q)/mi(q)
       =-KL(ui^q pi/mi(q) || pi).

Summing over the two fields gives VPC6. Therefore p'<0 contributes
the nonnegative term

    |p'| int R sum_i KL(pi_(i,c/p)||pi).

The adverse derivative k' ui^k log ui of the individual field weight
has not been omitted: it is part of this exact combined derivative.
On every compact preterminal interval q is finite, and ui^q|log ui|
is bounded. Positive approximation handles a zero colored moment.

This identity alone gives no bound for the Gaussian copy Fisher. In
particular, posterior relative entropy must not be treated as a
uniform quadratic score bound for arbitrary Gaussian-mixture priors.

## 6. Conditional clock calculation and the remaining gap

Assuming, and ONLY assuming, the complete current/copy estimate VPC11
with one Gamma independent of p and k=c/p, the favorable parameter
variation and the source interpolation imply

    (E^(1/c))'>=-(Gamma/c) p(t)/(T-t) E^(1/c)
                 -2C M^(1/c)/H.

For p(t)=p0/[1+log(T/(T-t))]^r, r>1, its coefficient has integral
Gamma p0/[c(r-1)]. The positive integrating factor is bounded; the
fixed-stage fine face is zero. Integrating from zero to T gives
VPC14 with the displayed exponential factor. All signs agree.

The missing premise remains a lower bound for the COMPLETE receiving
current, plus its actual observation-copy term. A fixed-p lower bound
whose constants diverge with k cannot be inserted into VPC11. Nor can
an additive headroom loss proportional to (T-t)^(-1) be discarded just
because its unweighted coefficient is small. A proof must retain the
true receiver cap, the common law, and any positive native or parameter
variation that pays that loss.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The conditional Jensen exponents
in the singular source test, together with the exact KL cancellation
when p and k vary simultaneously. Both are valid; neither supplies the
unproved current/copy estimate.

**ISSUES:** No material error found in the scoped statements. The word
"conditional" at VPC11--14 is load-bearing and must remain in every
summary and continuation checkpoint.
