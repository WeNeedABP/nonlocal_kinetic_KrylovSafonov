# Gaussian signed currents and critical native score budgets

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **GCS35-contact**.
Status: **proved same-prior auxiliary estimates; independent audit requested**.

Two corrections of emphasis are useful. First, a SIGNED Gaussian
even-row current has a linear ambiguity loss: the logarithm in GOC35
was unnecessary for that one-sided conclusion. Second, after integration
over all Gaussian velocity scales, the original Gaussian-noise second
moments of both Brier and Shannon loss have exact dilation identities.
The native classifier action pays those moments, including the formerly
uncontrolled ambiguity-weighted density score and coefficient gradients.

These statements preserve the actual posterior and source row. They do
not remove the horizontal kinetic current or justify spatial convolution
of the all-scale velocity Fisher estimate.

## 1. Direct one-sided Gaussian kernel bound

Use GOC35's arbitrary finite latent bit prior, Gaussian k_z=g_C(.-m(z)),
linear source jump map J, and ||C^(-1/2)J||<=1/r. Put u=int k_z dmu,
p=int I k_z dmu/u, and B=int u p(1-p). The original full even-row
current is

    Q_q=int mu(dz)int q(z,w)nu(dw)
             int [k_z(y-Jw)-k_z(y)](I-p(y))^2dy,
    0<=q(z,w)=q(z,-w)<=Lambda.                         (C1)

All complete receiving tails and hidden source indices are retained.
Whitening, with a=C^(-1/2)Jw and xi=C^(-1/2)(y-m(z)), gives

    [k_z(y-Jw)+k_z(y+Jw)]/[2k_z(y)]
         =exp(-|a|^2/2)cosh(xi.a)>=exp(-|a|^2/2).      (C2)

Because the source-square in C1 is nonnegative, C2 directly implies

    Q_q>=-Lambda B int [1-exp(-|C^(-1/2)Jw|^2/2)]nu(dw)
         >=-C_(d,sigma) Lambda r^(-sigma)B.            (C3)

The integrand is bounded by C min(|w|^2/r^2,1); it is integrable for
every 0<sigma<2. No absolute Gaussian likelihood ratio or weighted
rare-noise estimate is needed for this SIGNED lower bound.

If q>=c_*, split off the constant row as in NPC35:

    Q_q>=c_* int u(y)int|p(y+Jw)-p(y)|^2nu(dw)dy
                 -C(Lambda-c_*)r^(-sigma)B.             (C4)

The complete constant floor, not merely its small marks, is retained.
Finite annuli followed by the absolutely convergent paired Brier
current justify this formula and its nonnegative Dirichlet integral.

GOC35 exact **40c216a644e0b22bea13f30bffb996f9fdba6411** and its
audit **ccf7d80e1ec1b5468e0ebabd0b19e6f96e0d2574** remain valid.
C3 is stronger than its risk-logarithm lower bound. The logarithm
there arose from controlling an absolute small-mark kernel increment,
which is unnecessary after preserving the one-sided sign in C2.

The older GFC28, exact **2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd**,
already proves full Gaussian binary-power current bounds with a useful
additional small-power factor. Its proof and its remaining copy-Fisher
gate were read. C2--4 are a short direct bounded-Brier formulation;
they do not claim to supersede that stronger small-power theorem.

## 2. All-scale Gaussian negative current on the exact native carrier

Now retain the original base b=(t,x,...) and observe ONLY velocity
v+rZ. Use the exact classifier X(b,v)=I on the finite source prior mu,
with full original action

    D_X=int mu(db,dv,dI)int[1-X_I(b,v+w)]nu(dw)<infinity. (C5)

Let B_r,H_r be its true Brier and Shannon uncertainties. MVC35 and
GSV35 give respectively

    int_0^infinity B_r r^(-sigma)dr/r<=C D_X,
    int_0^infinity H_r r^(-sigma)dr/r<=C D_X.            (C6)

For the actual native SCP carrier D_X=O(alpha), at all sigma. Apply
C3 with C=r^2 Id,J=Id on each retained base fiber. This proves

    int_0^infinity (Q_(q,r))_- dr/r<=C Lambda D_X.       (C7)

The source row can depend arbitrarily on r; no derivative of that
row is taken. In particular C7 transfers MVC's paid one-sided
full-current conclusion from Student observers to GAUSSIAN observers.
Their horizontal Stein identity stays on the SAME carrier. It remains
an additional kinetic term, not a consequence of C7.

## 3. Exact weighted Gaussian second moments

Use the original joint representation Y=v+rZ. Let p_(I,r)(Y) equal
p_r(Y) for I=1 and 1-p_r(Y) for I=0. Define

    W_B(r)=int (I-p_r(Y))^2 |Z|^2 d(mu times gamma),
    W_H(r)=int [-log p_(I,r)(Y)] |Z|^2 d(mu times gamma). (C8)

Both refer to ORIGINAL Gaussian noise, not a new observation or a
noise law conditioned on a rare tag. The scale derivative of the
Gaussian is r partial_r g_r=(|Z|^2-d)g_r. The Euler gradients of
Brier are p^2,(1-p)^2; those of Shannon are -log(1-p),-log p.
Consequently the exact dilation identities are

    W_B(r)=d B_r+r partial_r B_r,
    W_H(r)=d H_r+r partial_r H_r.                      (C9)

For a compact prior these follow by differentiating the two degree-one
perspectives. The Shannon logarithms are integrable after Gaussian
smoothing; binary conditional moments of -log p_I of every fixed
order are uniformly finite. The Gaussian-noise moments are also finite,
so this use of the original log gradients is legal.

As in GSV, C6, monotonicity under Gaussian smoothing, and the bounded
mass cap make r^(-sigma)B_r and r^(-sigma)H_r vanish at both endpoints.
Integrating C9 by parts therefore gives

    int_0^infinity W_B(r)r^(-sigma)dr/r
                   =(d+sigma)int_0^infinity B_r r^(-sigma)dr/r,
    int_0^infinity W_H(r)r^(-sigma)dr/r
                   =(d+sigma)int_0^infinity H_r r^(-sigma)dr/r. (C10)

For arbitrary finite priors, increasing compact velocity restrictions
preserve C5 and decrease its right side. Gaussian outputs, derivatives
and posteriors converge at every fixed positive scale. Fatou then gives
the upper bounds needed below even without asserting an endpoint
identity before passage. In particular, in full generality,

    int_0^infinity [W_B(r)+W_H(r)]r^(-sigma)dr/r<=C D_X. (C11)

The actual Brier Gaussian-noise second moment has therefore been paid
without a pointwise rare-output logarithm. The stronger Shannon version
also pays an absolute, rather than squared, binary residual since

    1-p_I=|I-p| <= -log p_I.                            (C12)

No analogous upper bound for every higher raw noise moment is asserted.
Differentiating a higher weighted moment introduces additional posterior
scale-derivative terms with their own signs.

## 4. Ambiguity-weighted density and coefficient scores

At any one scale r, let A_r be a bounded scalar or fixed finite matrix
label on the ORIGINAL latent source, |A_r|<=L_A. It may vary measurably
with r and may contain the normalized small-mark covariance of the
actual row. Let

    A_i=E[A_r|b,Y,I=i],       Delta=A_1-A_0,
    U=p_r(1-p_r),            g=D_v log u_r.

For pure fibers all expressions involving U are assigned zero. Write
m_i=E[|Z|^2|b,Y,I=i]. Conditional Gaussian differentiation gives

    D_v A_i=-(1/r)Cov(A_r,Z|b,Y,I=i),
    g=-(1/r)E[Z|b,Y].                                    (C13)

Thus |D_v A_i|^2<=C L_A^2 r^(-2)m_i, with the fixed matrix dimension
included in C. The exact reversed binary weights satisfy

    int u_r U(m_0+m_1)
        =int (1-p_(I,r)(Y))|Z|^2 d(mu times gamma)
        <=W_H(r).                                       (C14)

Conditional Jensen and C13--14 imply

    int u_r U[|D_v Delta|^2+|Delta g|^2]
                                <=C L_A^2 r^(-2)W_H(r),
    int u_r U|g|^2<=r^(-2)W_H(r).                        (C15)

Integrating with C11 gives the critical all-scale bounds

    int_0^infinity r^(2-sigma)
         int u_r U[|D_v Delta|^2+|Delta g|^2]dr/r
                                         <=C L_A^2 D_X,
    int_0^infinity r^(2-sigma)
         int u_r U|D_v log u_r|^2dr/r<=C D_X.             (C16)

These are uniform over all choices of A_r. In particular no auxiliary
radial regularity or derivative of the scale-varying label is used.
The original density score, which cannot be dropped in a Gaussian
matrix current, is literally included in C16.

## 5. A finite-matrix Shannon current consequence

For clarity, suppose A_r is symmetric and lambda_A Id<=A_r<=Lambda_A Id,
with fixed positive bounds, and let Q_A^Sh be the Shannon first
variation of the exact observed second-order matrix moments
div_v div_v(int A_r k_r dmu_i). Put

    D=p_r A_0+(1-p_r)A_1,
    V=div_v Delta+Delta D_v log u_r.

Two integrations by parts at this same posterior give

    Q_A^Sh=int u_r D:(D_v p_r tensor D_v p_r)/U
                         +int u_r V.D_v p_r.            (C17)

For example the unintegrated Hessian term is
-int u_r Delta:D_v^2 p_r; its integration by parts supplies V.
The gradient-square coefficient is precisely D, not the other
posterior average (1-p_r)A_0+p_r A_1. Therefore

    Q_A^Sh >= (lambda_A/2) int u_r |D_v p_r|^2/U
                  -(C_d/lambda_A)int u_r U
                           [|D_v Delta|^2+|Delta g|^2]. (C18)

Fixed positive-scale localization and compact source restriction
justify these identities; C15 makes the relevant Gaussian pairings
finite without taking a derivative of the rough original coefficient.
The Brier version has

    Q_A^Br=2int u_r D:(D_v p_r tensor D_v p_r)
                       +2int u_r U V.D_v p_r,            (C19)

and its negative part is bounded by the same C15 cost after Young.

For an actual small-mark covariance at cutoff delta r, factor out
(delta r)^(2-sigma) from the source matrix. Its normalized bounds
lambda_A,Lambda_A are structural. C16 and C18 consequently pay its
entire integrated negative quadratic Shannon current by

    C delta^(2-sigma) D_X,                              (C20)

while retaining the nonnegative Shannon Fisher term. The analogous
Brier assertion follows from C19. The source matrix and both colored
matrix moments remain original. This is not the assertion that its
rough quadratic current is pointwise nonnegative.

## 6. Ancestry, verification, and exact remaining interface

Read and retained:

- NPC35 exact **215895212b035ea72f3ebee7ce3910887cafc093** and SCP35
  exact **b5c0031a012264a08b63ebb68981af038d1dc6cc** for the same-prior
  square identity and exact native source classifier.
- MVC35 exact **d773f6fffdada4b9e295079f132b2c989c328c51** for C6's
  Brier budget, and GSV35 exact
  **bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, independently audited at
  **8e38c7a1be2a211733da5e9284a72bb0d6ce3664**, for the Shannon budget.
- BGR27 v2 exact **bd492bf2be595774ac9e6634a668012f8a67462c**,
  especially BGR14--19, for the previously explicit Gaussian density
  score and matrix-current terms. C10--16 pay those particular terms
  over all VELOCITY scales by the new native Shannon budget.
- VCC exact **73692896ea51051c34296cea82fb197c2dc4f5b7**, GCC exact
  **4b738659fe6d23ddb24220bb7cfabe3f0ba8e359**, and GFC28 exact
  **2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd**, for their Gaussian
  current results and their explicitly retained horizontal/copy gates.

The direct C2 observation was reconstructed independently by the
challenge colleague. Its signed fourth-order refinement is separate
GFR35, exact **efaab656ec8606be00d63b26099ed3b7bfbefa60**, audited at
**ee097c89cb3a3263d479d81d62f7c222809130b4**. That result pays the
negative Taylor remainder by C delta^(4-sigma)r^(-sigma)B, which can
also be summed by C6 without an absolute fourth-moment estimate.

All estimates here condition on the ORIGINAL base. Extra spatial
convolution can increase label-relative velocity Fisher by making
velocity informative about the newly blurred position. It cannot be
silently inserted in C16. On a singular base carrier the present
velocity-current pairings are fiberwise well-defined; a full physical
entropy chain with a horizontal derivative needs its own legitimate
base regularization or weak formulation. The kinetic mixed term and
that passage remain unpaid. No full-phase occupation or Holder theorem
is asserted.
