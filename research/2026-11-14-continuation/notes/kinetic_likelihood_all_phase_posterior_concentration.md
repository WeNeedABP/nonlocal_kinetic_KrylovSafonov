# Every kinetic phase projection retains spread under a bounded-score likelihood

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **KLP**, version 1.
Status: proved auxiliary candidate; independent exact-hash audit requested.
This uses the actual native smooth law and a finite large-jump change of
measure. It is not an unblurred density theorem or a resolution of the
authoritative Holder target.

The new point is the POSITION part of the posterior. A last-jump argument
that conditions on a very young velocity reset does not directly spread
position. Here the complete finite large-jump skeleton is retained, and
its posterior count is paid by a constant-coefficient comparison.

## 1. Precise actual-law scope and theorem

Let q(t,x,v,w) be an original increment-even row in [lambda,Lambda]
against nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. For this theorem take the
all-mark smooth classical native rows of NLA/NGB and their actual
conservative laws, with X'=V and zero symmetric-truncation drift.
The constants below do not depend on the individual row derivatives.
The proof also applies to a specified nonanticipating finite-channel
construction with the skeleton disintegration used in Section 4.
It does NOT assert that an arbitrary nonunique rough weak law admits
that additional construction merely from its predictable compensator.

Fix an actual terminal interval [s,t], h=t-s in (0,1], and put

    rho=h^(1/sigma),       D_h=diag(h rho I_d,rho I_d).

Let L(x,v)>0 be bounded and C^1, with

    h rho |grad_x log L|+rho |grad_v log L|<=B.        (KLP1)

Here B is fixed; no lower bound for L is imposed. Let Pi_L be the
terminal phase law reweighted by L and normalized to mass one.
There are structural C and delta>0, also depending on B, such that
for every a,b in R^d with |a|^2+|b|^2=1, every c in R, and 0<epsilon<=1,

    Pi_L{|a.X_t/(h rho)+b.V_t/rho-c|<epsilon}
                                          <=C epsilon^delta. (KLP2)

An arbitrary initial probability at s is permitted. The estimate also
holds under conditioning on an older event/history and under positive
mixing of such laws. Its proof first fixes all numerical parameters.
Countable dense open slabs give the usual simultaneous measurable
posterior version. If beta is an inherited PTC projection exponent,
one possible choice is delta=beta/4.

The likelihood may depend on a displayed output f, provided KLP1 is
uniform in f. Consequently KLP2 is then pointwise in that output and
may be integrated against ANY nonnegative output weight. Multiplying
L by a rough positive factor bounded between two structural positive
constants preserves the result by direct measure comparison.

## 2. The small-jump law: exponential moments and all phase slabs

First consider only the original even marks |w|<=rho over an interval
of length h. Deterministic, prescribed large velocity impulses may be
inserted at specified times. Subtract their velocity sum and their
integrated position impulses, as well as the initial free flight.
The remaining normalized terminal increment is denoted by M=(M_x,M_v).
Its law can depend on the complete prescribed skeleton. Nevertheless
its small row remains predictable, increment even, and in the same
structural bounds.

Uniformly in that skeleton and its size, for every finite K>0,

    E exp(K |M|_1)<=C_K.                              (KLP3)

Indeed, a fixed scalar phase combination of M has stochastic-integral
coefficient

    (h-r)a/(h rho)+b/rho,     0<=r<=h.

At a small mark w=rho z its magnitude is bounded by
(|a|+|b|)|z|. The compensator of its exponential martingale is bounded
by the integral of cosh(C_K|z|)-1 over |z|<=1 against nu(dz), times
h rho^(-sigma)=1. This integral is finite since sigma<2. Localization
gives the exponential-moment bound for each signed linear combination;
summing over the finitely many coordinate sign choices gives KLP3.
No moment of the original initial velocity is used.

The same small process has the normalized phase concentration bound

    sup_c P{|a.M_x+b.M_v-c|<epsilon}<=C epsilon^beta,
                    |a|^2+|b|^2=1.                     (KLP4)

For clarity, append an independent original-even compound Poisson
velocity process with row lambda nu on |w|>rho, and append its position
integral. The resulting law has full stable-comparable predictable
characteristics, so PTC5 applies. Its normalized projection clock is

    int_0^1 |b+r a|^sigma dr>=c_(d,sigma)>0.

The independent no-added-jump event has probability exp(-C), because
h nu{|w|>rho}=nu{|w|>1}. On this event the terminal phase increment is
the small increment. This proves KLP4, including the conditional and
skeleton-uniform versions. The added process is used only for this
concentration estimate; it does not replace the actual law.

Let z_det be the deterministic terminal phase obtained from initial
free flight and the prescribed large impulses. KLP1 gives

    L(z_det) exp(-B |M|_1)
       <=L(z_det+D_h M)<=L(z_det) exp(B |M|_1).

KLP3 and a bounded-moment lower estimate therefore imply

    c_B L(z_det)<=E L(z_det+D_h M)<=C_B L(z_det).       (KLP5)

For a terminal slab E in KLP2, Cauchy--Schwarz and KLP3--4 give

    E[L(z_det+D_h M)1_E]
               <=C_B epsilon^(beta/2)L(z_det).         (KLP6)

The center in KLP4 includes the deterministic terminal projection of
z_det. All constants in KLP5--6 are independent of the number, marks,
and times of the prescribed large impulses.

## 3. Constant kinetic compound Poisson intensity comparison

Work for the moment at h=rho=1. Let Pi_kappa be the law of

    (sum_j (1-T_j)W_j, sum_j W_j),

where the points (T_j,W_j) have intensity
kappa dt 1_(|w|>1)nu(dw) on [0,1]. Let S_kappa be the independent
constant small-jump kinetic law with marks |w|<=1. Their convolution
is the full constant isotropic kinetic stable density P_kappa.

If a positive bounded function F on R^(2d) obeys
|grad log F|<=B in a fixed equivalent coordinate norm, then

    c_(B,kappa) F<=S_kappa*F<=C_(B,kappa) F.            (KLP7)

This follows from the bounded-jump exponential moments exactly as in
KLP3 and the two pointwise exponential likelihood comparisons. It is
valid also after arbitrary translations of F.

The one external input is the constant-coefficient kinetic density
comparison in Hou--Zhang, Theorem 1.1, arXiv:2410.18614v2,
equations (1.12)--(1.14): for fixed positive amplitudes kappa,kappa',

    c P_kappa'(z)<=P_kappa(z)<=C P_kappa'(z).           (KLP8)

To check the implication directly from their theorem, their profile is

    N_p(x,v)=(1+|(x,v)|)^(-1-p)
               (1+inf_(r in [0,1])|x-rv|)^(1-p),
    p=d+sigma>1.

For the constant row kappa, the two-sided bounds use
kappa^(-2d/sigma) N_p(kappa^(-1/sigma)(x,v)). Both arguments of the
profile are homogeneous under a simultaneous scalar dilation, so
two FIXED amplitudes have comparable profiles. Only the constant,
time-homogeneous reference process is used here; no spatially rough
coefficient heat-kernel result is imported.

Combining KLP7, P_kappa=Pi_kappa*S_kappa, and KLP8 proves

    Pi_kappa*F<=C Pi_kappa'*F.                         (KLP9)

Thus the comparison holds despite the atom and one-jump singular part
of the compound Poisson laws. It is a comparison after the stated
positive likelihood, not an assertion of a compound Poisson density.
Rescaling restores any h,rho with h=rho^sigma and KLP1.

Primary source checked directly on 2026-11-14:
https://arxiv.org/pdf/2410.18614 (v2 displayed in the paper);
Theorem 1.1 and Remark 1.2. Independent_route separately checked the
v2 HTML and the same amplitude specialization.

## 4. The actual finite large channel and its posterior count

On the SAME interval replace only the marks |w|>rho by the constant
original-even row lambda. Denote this base law by Q. All small marks
keep the actual original row. At the native smooth stage Q has the
usual construction from an independent constant-rate large-jump
Poisson skeleton and the small-row continuations between its points.
Conditional on that skeleton, subtraction of its deterministic
impulses gives precisely the small law of Section 2.

Let N be the number of large skeleton points. Conditional expectation
and KLP5 imply, for every fixed r>=1,

    E_Q[r^N L(Z_t)]<=C_B E_Pi_lambda[r^N L(z_det)].

Exponential tilting of a Poisson point process changes its intensity
from lambda to r lambda and supplies only the constant factor
exp((r-1)lambda nu{|w|>1}). Applying KLP9, then the lower bound in
KLP5, gives the uniform likelihood-weighted count bound

    E_Q[r^N L(Z_t)]<=C_r E_Q[L(Z_t)].                  (KLP10)

This is the normalization that cannot be replaced by the unweighted
Poisson moment. The observation may select a rare skeleton. KLP9
explicitly pays that selection, uniformly in the initial phase and
the location of the likelihood.

Likewise KLP6 and the lower KLP5 show, after mixing the skeleton,

    E_Q[L(Z_t)1_E]<=C epsilon^(beta/2)E_Q[L(Z_t)].     (KLP11)

The finite-channel likelihood of the actual q law P relative to Q is

    D=exp[-int_s^t int_(|w|>rho)(q-lambda)nu(dw)dr]
                         product_(j=1)^N q(T_j,Z_(T_j-),W_j)/lambda.

The actual q is evaluated at its genuine sending state. Therefore

    exp(-C)<=D<=(Lambda/lambda)^N,                     (KLP12)

with structural C since h nu{|w|>rho} is constant. This finite-rate
change keeps every small mark and all large receiving marks. Its
likelihood is a true finite-horizon martingale by the bounded intensity
ratios and Poisson exponential moments; it identifies the native smooth
actual law by the existing classical realization.

Use KLP12 for the denominator, and Cauchy--Schwarz with respect to the
positive measure L dQ for the numerator. KLP10 with
r=(Lambda/lambda)^2 and KLP11 yield

    E_P[L 1_E]/E_P L
      <=C [E_Q[(Lambda/lambda)^(2N)L]/E_Q L]^(1/2)
             [E_Q[L1_E]/E_Q L]^(1/2)
      <=C epsilon^(beta/4).

This proves KLP2. Every change of measure here proves an UNCOLORED
concentration statement. No native alpha error is raised to a power.

## 5. Native weights, exact scope, and prospective applications

The native g(v)=<v>^(-d-sigma) has bounded logarithmic gradient.
Multiplying an admissible likelihood by g preserves KLP1 with a
structural change in B, since rho<=1. Therefore KLP2 applies DIRECTLY
to the original endpoint-ground law g(V_t)dM_t after a true source-age
buffer. No ground-potential or likelihood Holder estimate is applied
to the native error budget. Its established linear alpha budget is
unchanged. The same observation holds for extra bounded positive
terminal weights with uniformly bounded logarithmic gradient.

For the exact IRA observation, at zero auxiliary Gaussian floor and
fixed f the parent likelihood is

    L_f(x,v)=tau^(-d) g(v)
       K_(A tau)((f-x)/tau-v) k((f-x)/tau),              (KLP13)

up to the output factor h(f)/z, which cancels from a posterior. The
relative derivative bounds for K and k give KLP1 at h=tau. Thus,
in the old-source range, the posterior retains concentration bounds
for EVERY normalized linear combination of X/(tau rho) and V/rho,
rho=tau^(1/sigma). In particular W=(f-X)/tau has slab spread at rho,
as does V; no inference from velocity spread to position spread is
being made. Positive convolution in f with the independent Gaussian
preserves the likelihood derivative bounds and therefore the X,V
conclusion for every positive floor. At a positive floor the identity
W=(f-X)/tau is replaced by W=(f-X-epsilon Z)/tau, so that W conclusion
must instead be applied at fixed Gaussian latent Z and then mixed.
The slab center may depend on that fixed latent Z, and its uniformity
permits this positive mixing. The terminal W assertion consequently
also survives every auxiliary floor.

This note does not yet use that spread to estimate IRA's terminal
reaction, BSD's physical-time/horizon integral, or a receiving field
trace. Conditional pair energies follow by layer cake, but retain
their displayed kinetic scales. No density, covariance moment, or
removal of spatial blur is implicit in KLP2.

Exact internal inputs: PTC b2e48bd3e2adf15c23fc469d1f9b6860b004ccca;
NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8;
IRA 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5.
SPV/FGP/GOP/PLP motivated the conditional-observation question, but
the all-phase proof above separately pays the entire large skeleton.
