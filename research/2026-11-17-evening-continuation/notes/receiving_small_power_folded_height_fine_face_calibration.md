# A small folded height does not pay the observed small-power fine face

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **FHC28**, version 1.
Status: complete static same-Gaussian calibration. This is not a
native kinetic law, does not satisfy the CPB curvature budget, and
does not refute the authoritative Holder problem.

The statement being tested is the proposed fine-face inference
from a sharp alpha-Hölder profile, balanced immutable colors,
small own-label error and small folded height. Those inputs alone
do NOT make

    integral P[u(1-u)]^p - a_f E min(F,1-F)

small at a polynomial logarithmic Gaussian width when p tends
to zero at the suggested rate. A dynamic estimate could still
exclude the calibration below; that estimate must be stated.

## 1. One smooth field and one four-point prior

Let alpha tend to zero, L=log(1/alpha), fix K>0, and put

    R=L^(-K), q=1/log L, d=4K alpha log L.                (FHC1)

For sufficiently small alpha, d<1/8 and q<1/4. In one velocity
coordinate use the four points

    v_1=0, v_2=R, v_3=4, v_4=4+R,

with probability masses

    ((1-q),q,(1-q),q)/2.                                (FHC2)

Assign original immutable bits and field values by

    I=(0,1,1,0),
    F=(0,1-d,1,d) at the four respective points.         (FHC3)

There exists a smooth bounded field 0<=F(v)<=1 with these exact
values and global alpha-Hölder constant at most one. To see this,
first prescribe each value on a small closed interval of radius
R/100 about its point. For the two close pairs the necessary
inequality is

    1-d <= (0.98 R)^alpha.

It follows from FHC1 for all sufficiently small alpha. All other
pairs have distance bounded below by a number greater than one,
so their value differences, at most one, satisfy the same metric
Lipschitz condition. The function |v-v'|^alpha is a metric for
0<alpha<=1. Its standard infimum extension, clipped to [0,1],
therefore preserves the stated Hölder constant. Convolution by a
smooth probability kernel supported in an interval of radius
R/1000 preserves that constant, remains bounded in [0,1], and
keeps the exact prescribed values at the four centers because
each center lies inside its constant plateau.

The phase field can be made independent of the other variables.
Its velocity Hölder estimate implies the corresponding same-time
kinetic sharp-modulus estimate. This construction is only a
smooth-profile calibration; no equation for the field is asserted.

The immutable original color probabilities are exactly 1/2.
The live mean is also E F=1/2. Moreover

    E|F-I|=E min(F,1-F)=q d=4K alpha.                   (FHC4)

Thus neither a rare initial color nor a changing color
normalization is responsible for the phenomenon.

## 2. The actual Gaussian live posterior

Observe V through independent Gaussian noise of variance R^2.
Let g_a denote the Gaussian density with mean a and that variance.
The actual total observation density is

    P=[(1-q)g_0+qg_R+(1-q)g_4+qg_(4+R)]/2.

The live color-one density is

    P_1=[q(1-d)g_R+(1-q)g_4+q d g_(4+R)]/2,          (FHC5)

and P_0=P-P_1. This is one fixed declared live prior. Its
posterior is u=P_1/P, with no receiving or ordinary-law refit.

For M_q=(1/4)log(1/q), consider the output region
|y|<=M_q R about the first cluster. There

    g_R(y)/g_0(y)=exp(y/R-1/2)
                              in [c q^(1/4),C q^(-1/4)].

The other cluster contributes an amount exponentially small in
R^(-2), uniformly on this region. It follows that

    c q^(5/4) <= u(y) <= C q^(3/4)                    (FHC6)

there, for small alpha. The symmetric output region about the
second cluster satisfies the same inequalities for 1-u. Their
combined P mass tends to one, because M_q tends to infinity and
each cluster consists of only two Gaussian means separated by R.

The same construction can be embedded in a product Gaussian phase
observation: unused independent coordinates cancel from the
posterior and integrate to one. A fixed nondegenerate normalized
kinetic covariance only changes structural constants after a
linear conditional-Gaussian calculation. No phase-density
assumption is involved.

## 3. The small-power face stays macroscopic

Choose any p=p_alpha in (0,1/2] such that

    p_alpha ->0,
    p_alpha log log L ->0.                              (FHC7)

In particular the proposed rate
p_alpha=c log log L/log L satisfies FHC7. On the regions of
asymptotically full output mass, FHC6 gives

    [u(1-u)]^p
       >=[c q^(5/4)(1-Cq^(3/4))]^p ->1.

The integrand is at most one everywhere. Therefore

    E_p:=integral P[u(1-u)]^p ->1.                     (FHC8)

If a_f<=C/(alpha log L), FHC4 gives

    a_f E min(F,1-F) <= C_K/log L ->0.

Consequently

    E_p-a_f E min(F,1-F) ->1,                           (FHC9)

rather than a quantity of order alpha^p. In fact alpha^p tends
to zero at the displayed suggested rate, while FHC9 stays
macroscopic. This proves the asserted failure of that static
fine-face inference.

For comparison, the ordinary immutable-bit posterior also has
rare probability of order q in the first cluster and the
complementary probability in the other. Its Brier risk is of
order q, in agreement with the established unfiltered
inverse-logarithmic information bound. Passing from Brier to
an exponent p tending to zero makes that remaining uncertainty
macroscopic again.

## 4. Scope and native obligation

The field and prior satisfy the stated balanced-mass, sharp
modulus, near-bit fidelity, and small folded-height hypotheses.
They are not an actual positive-age solution law of the native
kinetic equation. In particular the absolute velocity curvature
at these atoms is not bounded by the CPB order-alpha budget.
Nothing here contradicts a proof that uses that budget together
with the physical-time kinetic equation in a substantive way.

The calculation does rule out substituting
E_p-a_f E H_fold<=C alpha^p at this Gaussian floor solely on the
basis of those static hypotheses. A proposed coupled current
must either prove a stronger same-law fine estimate, use a
bounded-slope entropy with its complete current checked, or
retain an additional exact source/transition term.

This calibration was derived in response to the proposed
small-p folded-height correction. GEC27's sharp modulus and
unfiltered own-error scales motivate the parameters, but no
external theorem or unproved native law is used in the proof.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
