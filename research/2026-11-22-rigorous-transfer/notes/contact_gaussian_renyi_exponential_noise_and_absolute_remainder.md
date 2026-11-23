# Gaussian Renyi uncertainty, exponential noise, and absolute current remainders

Date: 22 November 2026 UTC. Author: `/root/contact_envelope`.
Identifier: **GRE35**.
Status: **proved auxiliary theorem; independent audit requested**.

The finite-order GLM35 bounds need not be summed with uncontrolled
constants. A direct negative-power argument gives a nonzero range of
Gaussian exponential-noise weights. It pays the ABSOLUTE fourth-order
Gaussian current remainder over all original velocity scales, with
the same posterior and original source row. The admissible open
Renyi and exponential-noise ranges have matching countertests beyond
their thresholds. No endpoint estimate or horizontal smoothing is
asserted.

## 1. Fixed original prior and statements

Use GLM35's fixed finite prior mu on `(b,v,I)`, exact source classifier
`X(b,v)=I in {0,1}` mu-almost everywhere, and full receiving action

    D_X=int mu(db,dv,dI) int |X(b,v+w)-I|nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,                    0<sigma<2.      (R1)

The retained base b is unchanged. The velocity observation is
`Y=v+rZ`, `Z~N(0,Id)`, with true densities `u_(i,r)`, carrier u_r,
and posterior probabilities p_(i,r). Define, for 0<epsilon<1,

    E_epsilon(r)=int u_r [sum_i p_(i,r)^(1-epsilon)-1].       (R2)

For every

    0<epsilon<sigma/(d+sigma),

one has

    int_0^infinity E_epsilon(r)r^(-sigma)dr/r
                                           <=C_epsilon D_X. (R3)

For every

    0<c<sigma/[2(d+sigma)],

the ORIGINAL Gaussian noise satisfies

    int_0^infinity r^(-sigma)dr/r int mu E_Z[
       exp(c|Z|^2)(-log p_(I,r)(b,v+rZ))] <=C_c D_X.         (R4)

Replacing the logarithm in R4 by the Brier source square
`(I-p_(1,r))^2` preserves the inequality. Constants may depend on
the displayed strict parameters. Both theorems are unnormalized
and allow arbitrary singular retained-base measures and arbitrarily
small color masses.

## 2. The source logarithm has a precise exponential range

For `0<=f<=1` with `D_f(v)=int[1-f(v+w)]nu(dw)<infinity`, write
`q(r)=-log P_r f(v)`. Then for every `0<eta<sigma/d`,

    int_0^infinity [exp(eta q(r))-1] r^(-sigma)dr/r
                                               <=C_eta D_f(v). (R5)

Here is the direct dyadic proof. As in GLM, `q(r)->0` at zero and
`q(2r)<=q(r)+d log 2`. Fix a dyadic orbit, put q_j=q(2^j r_0),
and d_j=1-P_(2^j r_0)f(v). If q_j<=1, then
`exp(eta q_j)-1<=C_eta d_j`. Otherwise take the LAST k<j with
q_k<=1/2. All intervening deficits satisfy
`d_l>=1-exp(-1/2)`, and
`q_j<=1/2+(j-k)d log 2`. A finite geometric sum therefore gives

    exp(eta q_j)-1
       <=C_(eta,d) sum_(l<=j) 2^(eta d(j-l)) d_l.            (R6)

Multiplication by `2^(-j sigma)` and Tonelli leave the summable
geometric series `sum_(n>=0)2^(-(sigma-eta d)n)`. Integration of
the dyadic starting radius and the Gaussian scale identity finish
R5. This retains the small-q linear gain at the fine end.

The strict source threshold is necessary: if f is the indicator of
the unit ball and v=0, then D_f(v)<infinity but
`P_r f(0)` is comparable to `r^(-d)` as r tends to infinity.
The integral in R5 diverges when eta d>=sigma. This observation
concerns R5; it does not decide the posterior endpoint in R3.

## 3. Negative Gaussian powers and the true Renyi posterior

Set `a=epsilon/(1-epsilon)`. Since epsilon is in the range of R3,
`a<sigma/d`. Choose a fixed `p_0 in (a d/sigma,1)`, and put

    rho^2=(1-p_0)/(1+a),
    K^2=(a+p_0)/(1-p_0),
    S=r/rho=sqrt(1+K^2)r,
    eta=a/p_0<sigma/d.                                    (R7)

The OU exponent flow starting at p_0 reaches -a at correlation rho.
GLM's direct logarithmic-Sobolev calculation, valid through exponent
zero for positive regularized f, consequently gives

    E_Z[(P_(Kr) f(v+rZ))^(-a)]
                                <=(P_S f(v))^(-eta).        (R8)

Indeed the input function is `f(v+S xi)`, and its OU output is
`P_(Kr)f(v+r xi)`. Its p_0 norm is at least its first moment to
power 1/p_0 because `0<=f<=1`. Raising the negative-power norm
inequality to power -a gives R8 with the stated orientation.
Regularize f by `(f+delta)/(1+delta)` and decrease delta to zero;
the inverse powers converge monotonically.

For any binary probability p and any decoder d, Holder gives

    sum_i p_i^(1/(1+a))
       =sum_i (p_i d_i^(-a))^(1/(1+a)) d_i^(a/(1+a))
       <=(sum_i p_i d_i^(-a))^(1/(1+a)).

Since the left side is at least one,

    sum_i p_i^(1-epsilon)-1
                         <=sum_i p_i(d_i^(-a)-1).            (R9)

No claim that p minimizes inverse-power loss is needed. Use the
ONE decoder `d_i=P_(Kr)X_i` in R9, integrate over the observed
prior, and apply R8 at each original sender. After subtracting one,
the result is bounded by `exp(eta q(S))-1`. Equation R5 and the
fixed change of radius S/r prove R3. All mixture integration is
nonnegative and the decoder has no access to hidden source indices.

## 4. Exponential ORIGINAL-noise weights

Fix c in the range of R4. Choose gamma>1 large enough that

    b_gamma=(1-gamma^(-2))/2,
    theta=c/b_gamma < sigma/(d+sigma),

and then choose `theta<epsilon<sigma/(d+sigma)`. At a fixed output
write

    a_i=u_(i,r),       A_i=gamma^d u_(i,gamma r),
    M=a_0+a_1,         N=A_0+A_1.

The exact Gaussian density ratio is

    E[exp(b_gamma |Z|^2)|b,Y,I=i]=A_i/a_i>=1.

Since `0<theta<1`, conditional Jensen gives

    E[exp(c|Z|^2)|b,Y,I=i]<=(A_i/a_i)^theta.                  (R10)

The following scalar inequality is decisive:

    sum_i a_i log(M/a_i)(A_i/a_i)^theta
       <=C_(epsilon,theta) N[
                     sum_i (A_i/N)^(1-epsilon)-1].          (R11)

To prove it let `m=min(a_0,a_1)`, `n=min(A_0,A_1)`. The minority
term is at most `m^(1-theta)N^theta log(N/m)`. For the majority
term use `a_major log(M/a_major)<=C m`; its bound is at most
`C m^(1-theta)N^theta`. The right-hand Renyi perspective is at
least `c_epsilon n^(1-epsilon)N^epsilon`, and n>=m. The ratio is
therefore bounded by a constant times

    (m/N)^(epsilon-theta)[1+log(N/m)],

whose supremum is finite because epsilon>theta. The zero-color
case is immediate by limits. This proves R11 with no density floor.

Equations R10--11 and homogeneity now yield the pointwise-scale bound

    int mu E[exp(c|Z|^2)(-log p_(I,r)(b,v+rZ))]
                                      <=C E_epsilon(gamma r). (R12)

Integrate in r and use R3. This proves R4 directly, without summing
finite-order moment bounds and without assigning an unconditional
Gaussian moment to a posterior noise distribution.

## 5. Both open parameter ranges cannot be extended past their thresholds

Here is one fixed-dimensional family of exact-classifier priors.
Give color zero mass 1-m at velocity 0 and color one mass m at
velocity e_1. Let X_m be a smooth bump equal to one on
`B_rho(e_1)`, zero outside `B_(2rho)(e_1)`, with
`rho=m^(1/(d+sigma))`; take m small so 2rho<1/4.
At the two actual sources X_m is exactly the correct bit, and

    D_(X_m)<=C[m rho^(-sigma)+rho^d]
                                  <=C m^(d/(d+sigma)).      (R13)

The minority estimate uses its plateau and the full stable tail;
the majority source sees a remote receiving bump of volume O(rho^d).

For r in [1,2] and output y in a fixed ball, the two unweighted
Gaussian profiles are comparable, so the true minority posterior
is comparable to m. Thus

    int_1^2 E_epsilon(r)r^(-sigma)dr/r
                                         >=c_epsilon m^(1-epsilon).

No R3-type bound by C D_X is possible when
`epsilon>sigma/(d+sigma)`.

The same priors test R4. Put `L=log(1/m)` and `r_m=(2L)^(-1/2)`.
For r in the interval
`[r_m,r_m(1+c_0 r_m^2)]`, observe the rectangle

    |y_1-1|<=c_0 r^2,          |y_perp|<=c_0 r,

with a fixed small c_0 (omit the second condition when d=1).
The likelihood ratio
`m g_(r^2)(y-e_1)/[(1-m)g_(r^2)(y)]` is between fixed positive
constants there. Hence the majority log loss is bounded below by
a positive constant. Its actual source Gaussian mass in this
rectangle is at least c m r, while
`exp(c|Z|^2)>=c' m^(-2c)`. Consequently the left side of R4 is
at least

    c'' m^(1-2c) r_m^(3-sigma).                            (R14)

If `c>sigma/[2(d+sigma)]`, R14/R13 tends to infinity; the power
of log(1/m) does not change that conclusion. Thus the R4 range
also cannot be enlarged past its threshold. These tests do not
decide either endpoint and are not kinetic-PDE counterexamples.

## 6. A full absolute Gaussian Taylor remainder at the same posterior

At each velocity scale r retain the same original prior and its
true posterior. Let the original latent source row be even with
`0<=q_r(z,w)<=Lambda`; it may depend arbitrarily on r and all
retained source indices. Define either nonnegative source slope

    psi_(I,r)(b,y)=(I-p_r(b,y))^2
    or
    psi_(I,r)(b,y)=-log p_(I,r)(b,y).

Let R_(delta,r) be the original small-mark current minus its exact
quadratic kernel replacement, namely the integral of

    q_r(z,w) psi_(I,r)(b,y) *
    [(g_(r^2)(y-v-w)+g_(r^2)(y-v+w))/2
          -g_(r^2)(y-v)
          -(1/2)w^T Hess g_(r^2)(y-v) w]

against `mu(dz,dI) nu(dw) dy` over `|w|<=delta r`. For every fixed
delta_0<infinity and `0<delta<=delta_0`,

    int_0^infinity |R_(delta,r)| dr/r
                       <=C_(d,sigma,delta_0) Lambda
                                      delta^(4-sigma)D_X.  (R15)

To verify it choose one c in R4's strict range. Gaussian derivative
formulas and Young's inequality give, uniformly for `|h|<=delta_0`,

    |D^4 g_1(Z-h)| <= C_(d,delta_0,c) exp(c|Z|^2)g_1(Z).

The polynomial Hermite factor and the likelihood factor
`exp(Z.h-|h|^2/2)` are both absorbed in that fixed quadratic
exponential. Taylor's integral remainder therefore bounds the
absolute bracket by

    C |w/r|^4 exp(c|Z|^2)g_(r^2)(y-v),    Z=(y-v)/r.

Its mark integral is
`C Lambda delta^(4-sigma)r^(-sigma)`. Equation R4 proves R15.
The quadratic moment is exactly the original source matrix
`(1/2)int_(|w|<=delta r) w tensor w q_r(z,w)nu(dw)`; it is
not recomputed from a posterior coefficient at a new carrier.

Finite paired annuli establish the identity first. The displayed
absolute domination passes both the small-mark and output limits.
The outer marks `|w|>delta r` have NOT been discarded: R15 is only
their complementary small-mark replacement error. Their full
incoming current must still be retained in any full-operator ledger.

The same argument gives each fixed higher even Taylor order, with
the corresponding `delta^(order-sigma)` factor. No uniformity in
the derivative order or arbitrary radius delta_0 is claimed.

## 7. Native conclusion and limits

GLM35, exact **34ebbaab128b6b5be3fee49158d1291445bf6d58**, audited
at **110ac0b9219b696a88719fe806dae6983095df83**, supplies the
negative-exponent OU calculation and the distinction between true
posterior and decoder losses. Its sourcewise dyadic method is
extended directly in R5--6. GSV35 and GCS35 remain the underlying
exact-classifier all-scale framework. GFR35, exact
**efaab656ec8606be00d63b26099ed3b7bfbefa60**, gives a different
pointwise SIGNED fourth-order lower bound without requiring R1.
R15 is an ABSOLUTE all-scale estimate and explicitly uses R1.

For SCP's actual native exact classifier, `D_X=O(alpha)`. Thus R3,
R4 and R15 all have O(alpha) right sides at all original velocity
scales, with no implementation-age restriction. The bounds are
stronger than a generic rare-output Gaussian logarithm. They do not
control an extra spatial observation, exchange an added bridge
clock with the physical clock, or prove the missing horizontal
current comparison. The exact unrestricted Holder target remains
unresolved.
