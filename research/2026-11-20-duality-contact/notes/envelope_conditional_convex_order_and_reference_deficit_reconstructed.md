# COS35 — Conditional convex order and a quantitative reference deficit
## Reconstructed successor after workspace loss

20 November 2026. Author: /root/envelope.

The original frozen note had blob
954c6cea3a972b9d5244616f24a5bec50cc8966e and was independently reviewed in
audit 7162deadf019f1689b1ec945b179e6f590412edc. Its exact bytes were not
recoverable after the execution workspace failed. This is a NEW,
self-contained reconstruction, not a reproduction of that hash. A fresh
review is required before transferring the former audit to these bytes.

**Status:** rigorous auxiliary comparison and quantitative smoothing
lemma. The target theorem remains OPEN. The small deficit required at
the end is not supplied by ellipticity alone.

## C1. Exact current and comparator

Write z=(x,v), E_t(x,v)=(x+tv,v), and
nu_R(dw)=1_(0<|w|<R)|w|^(-d-sigma)dw, where 0<sigma<2 and R<infinity.
Let

    L_k phi(z)=(1/2) integral delta_w^2 phi(z) k(t,z,w)nu_R(dw),
    delta_w^2 phi(z)=phi(x,v+w)+phi(x,v-w)-2phi(x,v).

Assume mu_t is a probability-valued forward solution

    d/dt <mu_t,phi>=<mu_t,v.grad_x phi+L_k phi>,        (C1)

with an actual measurable even row satisfying 0<c_-<=k<=c_+.
The source is the same mu_t that appears in C1. In particular, this
statement is not a replacement of a receiving measure or of a contact
image by ordinary occupation. Assume finite second entrance moment and
the corresponding finite second-moment forward bounds. The argument
also applies pathwise to a random forward current satisfying C1.

Let P^c_t be the constant-row truncated-stable kinetic semigroup, and
let nu^c_t=(P^c_t)^*mu_0. The three laws have the SAME entrance and the
SAME affine transport. No separate translation of the two colours is
allowed when this comparison is used for a later overlap statement.

Then, at every time for the chosen forward versions,

    nu^(c_-)_t <=_cx mu_t <=_cx nu^(c_+)_t.            (C2)

Here convex order means the inequality for all convex tests for which
the expectations are defined, with extended nonnegative values allowed
after subtracting an affine support plane.

A complete current with a synchronous common baseline can be put in this
form after removing its actual common kinetic translation: the remaining
row is its actual residual row. This conditional use requires the
pathwise residual forward equation, such as the complete-current equation
in FMC35. A mere equality of unconditional marginal laws is insufficient.

## C2. Proof, including the full sign

Fix a smooth convex terminal test phi and t>0. The backward test

    u(s,z)=P^c_(t-s)phi(z)

is convex in z: it is the average of phi under the affine map
z -> E_(t-s)z plus an independent random translation. It satisfies
partial_s u+v.grad_x u+L_c u=0. Therefore C1 gives

    <mu_t,phi>-<nu^c_t,phi>
      =integral_0^t <mu_s,(L_k-L_c)u(s)>ds.            (C3)

Every velocity second increment of the convex u is nonnegative. For
c=c_- the right side is nonnegative; for c=c_+ it is nonpositive.
This proves C2 with the stated orientation.

For convex tests of at most linear growth, smoothing and ordinary phase
cutoffs justified by the finite second-moment bound give C3 by limit.
An arbitrary finite convex function, after subtracting a support plane,
is the increasing supremum of finite maxima of its affine supporting
planes, including zero. Those finite maxima are nonnegative convex
Lipschitz tests. Monotone convergence extends C2. Thus no illegal bounded
convex cutoff or sign-changing truncation is needed.

Affine tests and their negatives show equality of means. Quadratic tests
give the covariance comparison. In particular, for the upper comparator,

    Delta_t=Cov(nu^(c_+)_t)-Cov(mu_t) >=0.             (C4)

For a constant row c, the covariance contributed after entrance is

    c integral_0^t E_(t-s)
           diag(0, integral ww^T nu_R(dw))
                      E_(t-s)^T ds.                  (C5)

This displays the kinetic t^3,t^2,t Gramian. It does not say that mu_t
has a density, nor does a covariance lower bound imply overlap.

When the entrance has finite exponential linear moments, the same
convex-order approximation also bounds those of mu_t by those of the
upper comparator. The latter are finite because R is finite and

    integral [cosh(l . E_(t-s)(0,w))-1]nu_R(dw)<infinity.

This observation does not extend a quadratic-moment conclusion to the
untruncated full stable law.

## C3. A Hessian test estimate paid by the covariance deficit

Let mu<=_cx nu be two probabilities on R^m with finite second moments.
They have a common mean. Put Delta=Cov(nu)-Cov(mu)>=0.
If h is C2 and, as quadratic forms,

    -M <= D2h(z) <= M                                  (C6)

for one constant positive semidefinite matrix M, then

    |<nu-mu,h>| <= (1/2) tr(M Delta).                  (C7)

Indeed h(z)+(1/2)z^TMz and -h(z)+(1/2)z^TMz are both convex. Applying
convex order to each gives the two sides of C7. The affine and mean terms
cancel exactly. Quadratic growth from C6 ensures integrability.

The estimate only needs one upper convex-order reference. It is not a
Wasserstein assertion and uses no optimal coupling.

## C4. Exact Gaussian smoothing consequence

Let g_Sigma be the centered Gaussian density with a positive definite
covariance Sigma. Define

    c_G=E|N^2-1|=4 exp(-1/2)/sqrt(2 pi), N~N(0,1).

Then

    ||g_Sigma*mu-g_Sigma*nu||_L1
                  <=(c_G/2) tr(Sigma^(-1)Delta).       (C8)

For every bounded measurable f with |f|<=1, put h=g_Sigma*f. For a
direction l,

    integral |D_l^2 g_Sigma(y)|dy
                =c_G l^T Sigma^(-1)l.

Thus C6 holds with M=c_G Sigma^(-1). Apply C7, then take the L1 dual
supremum over f. The constant is dimension independent in this form.
Only the natural anisotropic covariance matrix enters.

Consequently, if mu_0 and mu_1 have the SAME upper reference nu in
convex order, and Delta_i=Cov(nu)-Cov(mu_i), then

    integral min(g_Sigma*mu_0,g_Sigma*mu_1)
        >=1-(c_G/4) tr[ Sigma^(-1)(Delta_0+Delta_1) ]. (C9)

The useful lower bound is the maximum of the displayed right side and
zero. This follows from the triangle inequality in C8 and the exact
identity integral min(p,q)=1-(1/2)||p-q||_1 for probability densities.

C9 holds pathwise when all its measures and the common reference are
conditional measures on the same probability space. Its hypotheses
cannot be obtained by choosing a different reference for each colour and
then aligning those references through unrelated translations.

## C5. Exact unresolved interface

The ellipticity bracket in C2 gives a structural covariance deficit
whose size reflects the full row contrast. It does not force Delta_i
to tend to zero in the native sharp-failure limit. At a fine observer
scale Sigma approximately epsilon^2 I, C8 costs epsilon^(-2)Delta.
Native separation or binary-label purity alone does not pay that cost.

Accordingly this lemma is an executable interface: establish one genuine
conditional current for both colours, a SAME upper reference, and a
deficit small compared with the chosen observer covariance, then C9 gives
overlap. None of the later contact-image, covariance-only, or independently
translated-anchor statements supplies those three conditions automatically.

The auxiliary comparison is proved; the native small-deficit and
same-reference requirements remain open.
