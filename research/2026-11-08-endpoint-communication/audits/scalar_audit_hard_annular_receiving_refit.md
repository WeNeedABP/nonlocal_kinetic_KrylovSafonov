# Audit of the positive hard-annular receiving refit

Date: 2026-11-09 UTC. Reviewer: /root/scalar_endpoint.

Candidate: ../notes/hard_annular_positive_receiving_refit.md,
frozen blob f62fe6ce7a7eccd25857cd44ea588e9476f0b638.

Verdict: **NO_GAP_FOUND in the stated enlarged-box, colored forward-action
scope.** This verifies a receiving representation with an exactly constant
inner stable core. It does not verify a substituted physical process or a
new upper bound on the critical information clock.

Independence disclosure: the author sent the proposed Fourier inverse
before freezing. I independently checked the strip argument, scaling,
angular factor two, and the improved even-Taylor remainder and reported
those checks. This review reconstructs the complete frozen note and its
full-tail and normalization interfaces. The underlying LAR source was
read in full; its separate audit is not being represented as my work.

## 1. The Fourier inverse is well defined and exponentially decaying

For the fixed even smooth probability J, positivity on an open interval
implies |jhat(xi)|<1 for every real xi!=0. Equality in the triangle
inequality for its characteristic function would force an exponential
with nonzero frequency to be constant on that interval, which is
impossible.

Near zero, evenness gives

    1-jhat(zeta)=mu_2 zeta^2/2+O(zeta^4).

Consequently khat=zeta^2 jhat/(1-jhat) extends holomorphically through
zero with value 2/mu_2. To obtain one zero-free horizontal strip:

- Choose a disk where the displayed double zero is the only zero.
- On a fixed compact real region outside the disk the denominator
  has a positive minimum; continuity gives a thin complex neighborhood
  with no zeros.
- At large real frequency, integration by parts in the compactly
  supported density exp(eta r)J(r) gives uniform rapid decay for eta
  in a bounded interval, so |jhat|<1/2 there.

These three regions cover a sufficiently thin strip. The quotient
khat is rapidly decreasing on each smaller horizontal line. Contour
translation in the inverse Fourier integral therefore gives an
exponentially decaying K. Reality and evenness follow from the real
even multiplier on the real line. Its total mass is khat(0)=c_J>0.

The construction requires no sign for K. The claimed positivity is
instead proved after K acts on a slowly varying positive amplitude.

## 2. Scaling and exact distributional inversion

For K_R(r)=R^(-3)K(r/R),

    Fourier(K_R)(xi)=R^(-2)khat(R xi).

Thus the multiplier of Q_R=-a''+K_R*a is exactly

    xi^2+R^(-2)khat(R xi)
       =xi^2/[1-jhat(R xi)].

Multiplication by jhat(R xi)-1 gives -xi^2, the multiplier of a''.
This checks both the sign and the power R^(-3) in HAR3--4.
In the stated integrable class the distributional identity has
ordinary L1 representatives; no affine remainder or boundary datum
has been silently introduced.

## 3. Positivity uses an even second-order error

Evenness and the positive mass c_J of K give

    K_R*a-c_J R^(-2)a
        =1/2 int K_R(s) delta_s^2 a ds.

The relative second derivative and moderation in HAR5 imply

    |delta_s^2 a(v)|
        <=C H^(-2)s^2 exp(C_1|s|/H)a(v).

After s=R u the factor R^2 from the second difference exactly cancels
the R^(-2) mass scale of K_R. Its exponentially weighted second
absolute moment is finite uniformly when R/H is sufficiently small.
The error is therefore O(H^(-2))a. Including the -a'' term leaves
the same bound.

The positive leading term c_J R^(-2)a dominates that error for a
fixed sufficiently small R/H. This proves HAR7 with a positive
receiving rate, even though K itself may change sign. The modulation
assumption also implies the corresponding relative first-derivative
bound by differentiation. Together with integrability, these bounds
justify int a''=0 and the stated total rate.

## 4. The all-dimensional tensor and angular Jacobian

The LAR tensor for the EXCESS row k_i-a_0 on |w|<=R is positive
definite on every positive observed color fiber. Its eigenvalues are
comparable to R^(2-sigma)P_i, and its first two velocity derivatives
obey the stated relative bounds. The smooth homogeneous angular
formula therefore produces a_i(z,e) comparable to that same quantity
with uniform relative derivatives.

Applying the one-dimensional inverse along e gives a nonnegative,
e-even Q_i comparable to R^(-sigma)P_i. No derivative of the original
rough physical row is taken.

The density

    j_i(z,w)=2 Q_i(z,w/|w|)J_R(|w|)|w|^(1-d)

has the correct polar normalization. Integration over positive radii
and the full sphere counts the two signs of the one-dimensional
even kernel; the factor two is required. Its support is strictly in
R<|w|<2R. The forward action is

    int_S (J_R*_e Q_i-Q_i)dS
          =int_S D_e^2 a_i dS
          =div_v div_v A_i.

Every equality is on the same observed colored population.

For clarity, the outer term F_i^out in HAR8 is the outer EXCESS
(k_i-a_0) action, as is explicit in HAR16 and in the cited LAR
decomposition. Interpreting it as an additional full-k_i outer
action would double count a_0, but that is not the formula used
by the candidate.

## 5. Bounds, exact inner core, and full outer action

On R<|w|<2R,

    j_i/P_i <=C R^(-sigma-1)|w|^(1-d).

Dividing by |w|^(-d-sigma) gives a uniformly bounded multiplier because
|w|/R is bounded above and below. The copied original outer excess
is nonnegative, even, and bounded by Lambda-a_0. Consequently the
receiving row is in an enlarged structural interval, is exactly a_0
for 0<|w|<=R, and preserves the full original forward collision
distribution.

The nonconstant rate is O(R^(-sigma)). Since its multiplier is
uniformly bounded, its squared action against nu has that same
bound. The entire outer tail |w|>R is present. There is no discarded
far-field or a reinterpreted original exit value.

The construction is separate for each color. It does not prove a
single common receiving row. A zero color on an unchanged spatial
fiber can be assigned arbitrarily there because it carries no
colored measure; on every positive fiber the velocity observation
makes the required density positive.

## 6. Information scope and the remaining native interface

The common stable component a_0-A contributes its exact negative
posterior-jump square. The positive finite remainder admits the
usual upper bound by its maximum incoming rate times the old risk,
after dropping a nonnegative receiving prediction error. Hence
the last displayed information inequality in HAR has the stated
sign and rate C R^(-sigma).

At R proportional to tau^(1/sigma), that rate is C/tau. The hard
cutoff does not improve this integrability. The note keeps the
spatial transport correction and does not turn its colored
receiving rows into physical kinetic laws. It therefore does not
circumvent the same-box MCG obstruction, the common-row issue,
or the original native temporal-current obligation.

