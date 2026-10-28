# Actual terminal linear projections satisfy a power small-ball estimate

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete auxiliary quantitative theorem; independent audit
requested. It strengthens terminal nonatoms, not terminal densities.

## PTC1. Scalar velocity theorem

Let U be a finite cadlag real semimartingale on [0,T], with no continuous
martingale part, zero symmetric-truncation drift, and actual predictable
increment-even compensator K_t(w)dw dt satisfying

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    0<sigma<2.

There are beta>0 and C<infinity, depending only on lambda,Lambda,sigma,
such that for every deterministic 0<t<=T and r>0,

    sup_a P(|U_t-a|<=r) <= min(1,C (r/t^(1/sigma))^beta).
                                                               (PTC1.1)

No initial moment, density, Markov property, or coefficient regularity
is required. The same assertion holds conditionally after a deterministic
or stopping base time, with elapsed time in place of t and the same
constants, whenever the future interval is available.

## PTC2. Two original-law estimates

The first input is the quantitative event already proved in FCR2,
counter_bv_focal_rigidity.md, Git blob
775a04e4550b65c10e010bb23cd901c08bf592b7. Over an interval of length
delta, its selected original jump event has conditional probability
at least p>0 and ends with

    |U_(s+delta)-a| >= (5/8) delta^(1/sigma),

uniformly in the F_s-measurable starting state and target a. Its
compensator likelihood and residual estimate are scale-invariant;
the endpoint event, rather than only its nonatom corollary, is used.
Choose theta=2^sigma and delta=theta r^sigma. Then for q=1-p<1,

    P(|U_(s+delta)-a|<=r | F_s) <= q.                 (PTC2.1)

The second input is the original maximal tail estimate, obtained by
splitting jumps at a fixed multiple of u and applying conditional
Doob to the smaller compensated jumps:

    P(sup_(0<=v<=delta)|U_(s+v)-U_s|>u | F_s)
        <= C_0 delta u^(-sigma).                     (PTC2.2)

It holds at every order because all truncation drifts vanish by
symmetry; no first moment of the large jumps is used. Both estimates
remain valid after initial conditioning, and neither replaces the
actual predictable coefficient by a prescribed deterministic row.

## PTC3. Concentration-function recursion

Define Q(t,r)=sup_a P(|U_t-a|<=r). Fix R>=2, let delta=theta r^sigma<t,
and set t'=t-delta. Condition on F_(t'). If |U_(t')-a|<=Rr, use
(PTC2.1). On the annulus

    2^j Rr < |U_(t')-a| <= 2^(j+1)Rr,   j>=0,

ending in the target r-ball requires an increment of size at least
2^jRr-r >= 2^(j-1)Rr. Estimate (PTC2.2) therefore gives

    Q(t,r) <= q Q(t',Rr)
       + D R^(-sigma) sum_(j>=0) 2^(-j sigma)
                                      Q(t',2^(j+1)Rr),       (PTC3.1)

where D=C_0 theta 2^sigma is structural. The annulus mass was bounded
by the mass of its containing ball, so this requires no transition
kernel or independence. Suprema over the target center commute with
this upper estimate.

Choose R large enough that

    D R^(-sigma)/(1-2^(-sigma)) < (1-q)/4.

At beta=0 the following expression is then strictly below one:

    F(beta)=2^(beta/sigma) [q R^beta
       + D 2^beta R^(beta-sigma)/(1-2^(beta-sigma))].

By continuity, choose 0<beta<sigma with F(beta)<1.

## PTC4. Induction in the radius-to-time ratio

Put x=r/t^(1/sigma) and x_0=(2 theta)^(-1/sigma). Choose C>=x_0^(-beta).
For x>=x_0, the desired estimate Q(t,r)<=C x^beta follows from Q<=1.
Prove it successively on the ratio bands

    x_0 R^(-n) <= x < x_0 R^(-(n-1)),    n=1,2,... .

In such a band x<x_0, so delta<=t/2 and t'>=t/2. Every radius r'
appearing on the right of (PTC3.1) is at least Rr, and hence

    r'/(t')^(1/sigma) >= R x.

Its ratio lies in an already proved larger band, or in the trivial
base region. The induction hypothesis and t/t'<=2 yield

    Q(t,r) <= C (r/t^(1/sigma))^beta F(beta)
        <= C (r/t^(1/sigma))^beta.

This induction is in a discrete ratio scale, not an unproved induction
over continuous physical time. It applies simultaneously to all t and
all centers. Every positive ratio lies in one finite band, proving
(PTC1.1). Conditional versions use exactly the same recursion under
the conditional original law and uniform estimates PTC2.

## PTC5. Exact focal transform gives every linear kinetic projection

Now let (X,V) be an actual kinetic law in dimension d, with X'=V and
the usual d-dimensional increment-even stable bounds at order sigma.
Fix a deterministic terminal time t>0 and vectors a,b in R^d, not
both zero. Define, for 0<=s<=t,

    g(s)=b+(t-s)a,
    Y_s=a dot X_s+g(s) dot V_s.

Integration by parts cancels the kinetic drift exactly:

    dY_s=g(s) dot dV_s,
    Y_t=a dot X_t+b dot V_t.                         (PTC5.1)

For g(s) nonzero, projection of the d-dimensional jump kernel gives
a scalar increment-even density bounded above and below by structural
constants times

    |g(s)|^sigma |z|^(-1-sigma).

This follows directly by integrating the kernel over the orthogonal
hyperplanes; the integral of (1+|y|^2)^(-(d+sigma)/2) is finite and
positive. There is no truncation drift because every projected row is
even. The deterministic clock

    A_t=integral_0^t |b+(t-s)a|^sigma ds

is positive. Its cumulative version is continuous and strictly
increasing, since the affine vector g can vanish only at one time
unless a=b=0. After its deterministic inverse time change, Y has
uniform scalar stable bounds with structural constants depending
only on d,sigma,lambda,Lambda. The possible single zero of g has
zero clock measure and causes no extra drift or jump.

Applying PTC1 at operational time A_t gives

    sup_z P(|a dot X_t+b dot V_t-z|<=r)
        <= min(1,C (r/A_t^(1/sigma))^beta).           (PTC5.2)

The initial scalar value a dot X_0+(b+t a) dot V_0 may be arbitrary;
PTC1 places no condition on it. Thus this is an actual-law estimate,
not an endpoint-density argument or a change of the original paths.

For |a|^2+|b|^2=1 and t in a fixed compact subinterval of (0,T], A_t
has a uniform positive lower bound, by continuity and compactness.
Consequently all normalized terminal linear phase projections satisfy
a uniform power small-ball bound away from initial time. In particular
X_t and V_t have quantitative projection concentration estimates.

## PTC6. What this pays and what it does not

Each terminal scalar projection has finite q-energy for q<beta and
annihilates sets of Hausdorff dimension less than beta. The theorem
does not claim beta>=1, ordinary absolute continuity, or finite phase
energy above dimension one. Purely singular actual marginals are
compatible with a positive but small concentration exponent.

In particular this does not by itself supply the equal-physical-time
supercritical phase-energy decomposition missing in the ballistic
transfer interface. SPE/PPE and SCM remain distinct time-erased
geometric results. The quantitative terminal estimate strengthens
the former point-nonatom input without resolving that interface or
the original general Holder target.
