# Binary coefficient centering, general concave risks, and priced killing

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **BCC27**, version 2.
Status: exact auxiliary identities; independent audit requested.
No complete current inequality or unrestricted Holder theorem is claimed.

This note records a scalar all-contrast square completion for the
coefficient-gradient part of the binary current. It retains the density
score as a separate, unpaid term. A second calculation identifies the
precise benefit and cost of replacing Brier risk by a more singular
concave binary risk. The final section gives a bounded-hazard entropy
payment; it does not apply that estimate to an arbitrary hard exit.

## 1. One physical direction and a literal bounded coefficient label

At a fixed positive Gaussian observation let P_i be the two original
color densities, P=P_0+P_1, u=P_1/P and U=u(1-u). A latent scalar
coefficient a has bounds lambda<=a<=Lambda. Its conditional means are

    A_i=E[a|Y,I=i], A=E[a|Y], C=Cov(I,a|Y)=U(A_1-A_0).

Use a prime for ONE fixed physical derivative direction in observation
space. The auxiliary unit heat below acts in that same direction and
holds the latent label and prior fixed. In particular it is not an
unjustified replacement by the full kinetic covariance derivative.
Write g=(log P)'. Positive Gaussian observations justify the displayed
identities by cutoff and their weighted score bounds; alternatively
they can first be checked on positive smooth periodic data.

If the physical colored diffusion flux is P_i A_i and the backward
copy subtracts theta P_i, the exact Brier copy-minus-physical current is

    J_B=-2 int P(C'+Cg)u'-2 int P(A-theta)(u')^2.       (BCC1)

This is the C=U Delta form of BGR16. The coefficient heat identities are

    A_tau=A''+2g A', u_tau=u''+2g u',
    C_tau=C''+2g C'+2u'A'.                            (BCC2)

The extra covariance source 2u'A' must be retained.

## 2. Centering above the whole coefficient interval

Choose a constant b>=3 Lambda, and set

    a_bar=A-b, D=b^2-a_bar^2=A(2b-A)>0,
    Psi_b=int P C^2/D,
    z=C A'/D.                                       (BCC3)

BCV's exact coefficient-bit identity, or direct differentiation using
BCC2, gives

    -partial_tau Psi_b
       =int P {2/D (C'+2a_bar z)^2
                         +2(z-u')^2-2(u')^2}.        (BCC4)

Denote the braces by Q and remove only the density-score term from
BCC1, defining the explicitly PARTIAL current

    J_B^0=-2 int P C'u'-2 int P(A-theta)(u')^2.

There is the following exact pointwise square completion:

    b Q+2C'u'+2(A-theta)(u')^2
      =2b/D [C'+2a_bar z+D u'/(2b)]^2
          +2b [z-Au'/b]^2
          +[A-3A^2/(2b)-2theta](u')^2.              (BCC5)

No assumption on the size or sign of A' enters this algebra. Since
b>=3Lambda, its last coefficient is at least lambda/2-2theta.
Consequently, if 0<=theta<lambda/4,

    J_B^0 <= -b partial_tau Psi_b
                     -(lambda/2-2theta)int P(u')^2. (BCC6)

Thus the common coefficient-gradient term, with the density score
temporarily omitted, has an all-contrast payment. Centering at the
midpoint of [lambda,Lambda] would hide this possibility. The choice
b above the entire interval is essential to this particular proof.

The FULL supported identity/inequality is instead

    J_B <= -b partial_tau Psi_b
          -(lambda/2-2theta)int P(u')^2
          -2 int P C g u'.                          (BCC7)

The last term has not been discarded or declared paid. In particular,
BCC6 is not a theorem for the full physical current.

### 2.1 Exact randomized coefficient channel and size

Independently conditional on the original latent variables, draw a bit
J with

    P(J=+|a)=a/(2b), P(J=-|a)=1-a/(2b).

The two observation densities and color posteriors are exactly

    P_+=PA/(2b),         u_+=u+C/A,
    P_-=P(2b-A)/(2b),   u_-=u-C/(2b-A).             (BCC8)

Both are positive Gaussian mixtures of the SAME original population.
Their summed Brier risk is B-Psi_b. In particular Psi_b>=0 and
revealing this extra randomized coefficient bit is not a free
replacement of the original observation. Its effect is precisely
the stated potential. Its coefficients have fixed positive lower
likelihoods depending on lambda,Lambda,b, so that this extra-observation
risk is comparable to B, with those constants retained.

For example, the kernel generating J=- is at least
1-Lambda/(2b), hence monotonicity and homogeneity of Brier risk imply

    B-Psi_b >=(1-Lambda/(2b)) B.

Also |C|<=U(Lambda-lambda), and therefore

    0<=b Psi_b
       <= b(Lambda-lambda)^2/[lambda(2b-Lambda)] int P U^2
       <= C_(lambda,Lambda) B.                     (BCC9)

Its fine face consequently tends to zero whenever the actual Brier
risk does. A coarse subtraction by this potential and every auxiliary
amplitude factor must still be tracked in a complete rectangle.

### 2.2 Why the Gaussian score does not disappear in BCC7

The two positive mixtures in BCC8 separately satisfy the Gaussian
log-Hessian lower bound. This is a useful exact structure, not yet a
payment of the remaining score.

In the formal b->infinity limit, b Psi_b tends to
(1/2)int PC^2/A. With n=PA and r=u+C/A, direct completion gives

    J_B=-(1/2)partial_tau int PC^2/A
          -int n(r')^2-int P(A-2theta)(u')^2
          -2int PCg u'.                            (BCC10)

This agrees with BCV's positive-A identity and still contains the
same total-density score. Replacing its last integral by a separate
absolute estimate may lose the all-contrast gain.

Moreover BCC4 acts in one fixed direction. A kinetic covariance
derivative contains additional directions and possibly changing
latent focal coordinates. Psi_b is not known to be monotone under
all those additional heat directions. No covariance-order comparison
is inferred from BCC6.

## 3. General concave binary risks and an explicit tradeoff

Let h be concave on [0,1], h(0)=h(1)=0, and w=-h''>0 in (0,1).
For H_h=int P h(u), two integrations by parts give the exact identity

    J_h=-int P w[(C'+Cg)u'+(A-theta)(u')^2].         (BCC11)

Terms involving h''' cancel before this formula. It is not correct
to append an extra h''' term to BCC11 after that cancellation.

Set D_h=sqrt(w) C and z'=sqrt(w) u'. Then

    J_h=-int P(D_h'+D_h g)z'
          -int P[A-theta-(w'/(2w))C](z')^2.         (BCC12)

For w=U^(-p), 0<=p<2, the effective coefficient is

    A-(w'/(2w))C
       =[(1-p/2)(1-u)+(p/2)u] A_0
          +[(1-p/2)u+(p/2)(1-u)] A_1.              (BCC13)

It is a convex combination of A_0,A_1 and stays between lambda and
Lambda, with no small-contrast hypothesis. At p=1 it equals
(A_0+A_1)/2. This does not itself pay the transformed coefficient
gradient or score.

For 1<p<2, put beta=2-p. The symmetric h normalized by its zero
endpoint values is of order u^beta near zero and (1-u)^beta near one.
It is finite and bounded; on a subprobability measure,

    H_h<=C_p B^beta,
    int P D_h^2 <=(Lambda-lambda)^2 int P U^beta
                                      <=C B^beta. (BCC14)

Thus a fixed p<2 preserves a vanishing fine face. At p=2 the endpoint
primitive is logarithmically divergent; that endpoint cannot be used
as a bounded binary risk.

For a literal randomized coefficient channel, Jensen's exact deficit

    Q_h=H_h-sum_j int P_j h(u_j)

has directional auxiliary derivative

    -partial_tau Q_h
       =sum_j int P_j w(u_j)(u_j')^2
                           -int P w(u)(u')^2.      (BCC15)

No sign is assigned to the difference. Formula BCC15 is a possible
starting point for an all-contrast signed calculation, not its result.
All singular-posterior formulas can first be made on compact posterior
subintervals and then used only when their displayed integrals converge.

There is a real killing tradeoff: the color-1 first variation of H_h
is h(u)+(1-u)h'(u), which is of order u^(1-p) near u=0 when p>1.
It is more singular than Shannon's logarithm. A small mass of hard
exits does not pay this derivative. Brier's bounded exit derivative
is special and cannot be retained while changing h.

## 4. What a bounded soft-killing hazard does pay

Suppose, separately, that a nonnegative killing hazard in the actual
latent state is bounded by kappa. After the same positive observation,
its color sink satisfies 0<=k_i(t,y)<=kappa P_i(t,y). Let

    m=sum_i int_0^T int k_i(t,y)dy dt,
    int P(t,y)dy<=1.

For Shannon conditional entropy the exact removal debit satisfies

    sum_i int k_i log(P/P_i)
                             <=m log(2 kappa T/m). (BCC16)

If m=0 its value is zero. To prove it use k_i<=kappa P_i to replace
the logarithm by log(kappa P/k_i). The measure on (t,y,i) having
density P/(2 int P dt dy) is a probability measure. Nonnegativity
of relative entropy for k_i/m gives the bound with the actual
total spacetime mass, and replacing that mass by T only enlarges it.
This proves the logarithmic cost rather than identifying it with m.

For ANY degree-one concave risk above, positivity of its two first
variations and Euler's identity give the different bound

    sum_i int k_i partial_(P_i)[P h(u)]
                                  <=kappa H_h(t). (BCC17)

For Brier this is the direct identity
`k_0 u^2+k_1(1-u)^2<=kappa P U`.
For an unscaled bounded-label coefficient potential, its individual
color-i removal derivative is bounded by C(1-u_i), not by C U.
After using k_i<=kappa P_i and summing the colors, its removal
contribution is bounded by C kappa B. A crude total mass bound has
no automatic p-1 factor. This distinguishes the derivative itself
from its bounded-hazard weighted integral.

BCC16--17 apply to a declared bounded hazard. They do not assert that
the first gray hitting time in GGF has such a hazard. That stopping
measure can have an atom, a continuous hitting part, or arbitrarily
large statewise jump intensity. Nor do these formulas show that a
soft kill has GGF's hard-stop fine face. Its survival/fine-face
comparison and the resulting physical Gronwall cost remain separate
obligations.

## 5. Provenance and exact next calculation

- BCV27, `alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
  blob `26a80737e803e717c29fc3b48f445d21c3d0dee7`: literal coefficient
  bit, nonlinear heat identity, and the positive-mixture score interface.
- BGR27 corrected v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c`: full same-prior
  binary currents and the corrected actual full-phase width budget.
- GGF27 v2, `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  blob `1586efce4a48fbcfa1844ca5ee67918e88cb2065`: actual hard-gray
  stopping, fine faces and the exact BV exit conventions.

The far-above-interval square BCC5, the general-risk transform, and the
bounded-hazard payment were derived here. BCC5 is also independently
verified as a rational-polynomial identity by the accompanying symbolic
script; that check does not verify an unproved analytic boundary term.

BSC27 now gives an exact static countertest to the proposed completion
of BCC7 by only C kappa B, even with both positive Gaussian channels,
balanced original colors and compact latent support. Its proof is
`alternative_coefficient_bit_score_gaussian_overlap_countertest.md`,
blob `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f`. The countertest does
not invalidate the no-score square above. It prevents claiming that
Gaussian semiconvexity alone pays its retained score in this form.

Next executable action: use a different complete entropy/potential
pair, such as the geometric Hellinger calculation, and retain every
extra kinetic covariance direction. Do not retry the BSC-refuted
fixed Brier completion without an additional specific hypothesis.

Version 1 (`776bae19ef3c32d2e252f26ceb8b73463fc990df`) is preserved.
Version 2 clarifies the bounded-hazard gradient wording identified
by alternative_route's audit and records the subsequent score test.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
