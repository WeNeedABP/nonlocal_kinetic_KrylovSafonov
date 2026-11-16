# Audit of the exponential-offset entropy flux identity

Date: 2026-11-16 UTC. Reviewer: `/root/native_current`.
CANDIDATE_VERSION: EOF v1,
`../notes/fourier_exponential_offset_entropy_flux_and_shear_prior_gate.md`,
Git blob `a9bcac2906cf4ad89a264219455fe46eadf9b477`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: exact local bytes read in full and
hashed; independent reconstruction of the frozen kernel, distributional
flux, finite-rate entropy chain and all signs. I authored the inherited
OAH/LBE inputs and discussed the conditional shear-mean obstruction
with the author before this note was frozen. That collaborative
provenance is disclosed; this is not formal verification.
VERDICT: **CHECKED / NO_GAP_FOUND** in the stated finite-rate identity
and obstruction scope. No estimate of the surviving flux or K score,
and no target theorem, was checked or proved.

## 1. Actual running weight and complete tails

The factor exp[-kappa(T-r)e] is evaluated on the same auxiliary e,
same actual q^(g_e) physical path and same true anchor T. Its physical
time derivative is positive, kappa e times the factor. It is one on
the true terminal diagonal. Restricting to compact positive shears and
late true anchors retains the existing source lower bound. Therefore
the face claims do not hide a spatial-offset terminal or a new process.

I independently transformed the weights:
pi=e^2 chi, dT=dxi/e, and B-T=L-xi/e give exactly
(Le-xi)chi(e)exp(-kappa xi)W(e). The e-weighted G^(1) has one
additional factor e. Its mass is bounded by

    int e chi W int_0^(Le)(Le-xi)e^(-kappa xi)dxi de
       <=(L/kappa)int e^2 chi W de.

The displayed OAH source-prefix bound therefore suffices without a
new e moment. Likewise K^(1) is bounded by L int pi W, and the exit
measure by the same quantity. The complete shear and physical tails
are retained. Finite-history kinematics gives the stated determinants
T-s and r-s and therefore absolutely continuous densities almost
everywhere; multiplying their integrable path weights by e or the
running exponential does not invalidate that argument.

## 2. The spatial derivative and all three terms

For a test phi(y,z), the distributional derivative of G^(1) is minus
its integral against phi_y. Since d_xi phi(x-xi,v+e)=-phi_y, this
equals the xi integration-by-parts expression. The lower boundary is
-Le phi(x,v+e); the upper boundary is zero because Le-xi vanishes.
The negative derivative of (Le-xi)e^(-kappa xi) is
[1+kappa(Le-xi)]e^(-kappa xi).

Multiplying by e chi W gives precisely

    partial_y G_I^(1)=-l_I+K_I^(1)+kappa G_I^(1).

No q, physical-state or posterior derivative enters this derivation.
Each right-hand term has an L1 density for almost every r, so the
claimed L1 weak derivative of G^(1) is legitimate. In particular its
pairing with a bounded measurable entropy score is an ordinary L1
integral; it is not a distribution paired with an inadmissible test.

## 3. Collision sign and running-weight cancellation

At fixed actual physical path, r and xi, the extra exponential is
constant in e. OAH13 therefore retains exactly its original lower
bound for the parameter adjoint. The LBE scores are nonnegative and
bounded, so the entropy collision contribution is bounded BELOW by
-C times the live entropy. Its sign in EOF8 is correct.

The finite-rate forward equation gains the positive source vector
kappa G^(1) from differentiating the running weight. In the entropy
chain it contributes kappa sum_I int G_I^(1)gamma_I. Solving the
spatial identity for l_I and subtracting its score cancels that exact
kappa term. The remaining signs are therefore

    R'=Birth+Collision+sum gamma_I partial_y G_I^(1)
                                      -sum K_I^(1)gamma_I.

The K score is nonnegative and enters with a minus sign. Neither
term can be discarded as favorable without a further argument.

## 4. The second posterior is necessary

Let ptilde be the posterior of G^(1), not G. At fixed eta the
perspective Phi_eta is Lipschitz on the nonnegative cone. Its Sobolev
chain rule in y gives
sum gamma_I(ptilde)partial_yG_I^(1)=partial_y Phi_eta(G^(1)).
The latter has zero integral by L1 cutoff and Fubini in z. At the
simultaneous zero set all component derivatives vanish almost
everywhere, so the chosen score version there is harmless.

Subtracting this zero integral yields EOF12 exactly. The factor
relation ptilde_I=p_I bar_e_I/(sum_J p_J bar_e_J) follows directly
from G_I^(1)=bar_e_I G_I. Equality of the conditional e means would
make the two posteriors coincide, but no supplied hypothesis enforces
it. The note does not replace the means by an uncolored average.

Finally the pointwise K-to-G kernel ratio is
e/(Le-xi)=1/(L-tau). Its divergence near the fixed upper anchor is
correct. This disproves only the proposed pointwise same-weight
domination from these kernels; it is not asserted to rule out a
native integrated estimate.

## Scope and remaining obligation

EOF is a valid exact alternative form of the LBE terminal-prior
issue. Its lower-bound gate concerns the signed flux minus the
nonnegative K score, with the stated actual law and complete faces.
That gate remains open. This review does not upgrade either the
conditional identity or the frozen-prior observation to a solution
or counterexample for the authoritative target.
