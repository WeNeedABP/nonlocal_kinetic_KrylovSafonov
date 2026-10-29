# Exact binary spatial pressure, and the stable-tail birth correction

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** new identities and source-scope correction, reconstructed by
the author; independent review requested. No positive-age current bound
or resolution of the unrestricted target is claimed.

This note follows the original-law spatial tag in OLU and the first
fresh receiver in FSR. It distinguishes a finite-moment auxiliary law
from the full stable law. That distinction matters even at age zero:
for sigma<=1, the full stable spatial risk need not have the purely
ballistic second-order expansion suggested by the initial velocity
variance.

## MSP1. A legitimate finite-moment auxiliary law

Start with one actual conservative cohort of the first receiver,
including its immutable I and its full past in the initial sigma-field.
Its velocity jump compensator is

    k_a(w)|w|^(-d-sigma)dw da,  lambda<=k<=Lambda,  k(w)=k(-w),

and X_a=X_0+integral_0^a V_r dr. Take a centered, smooth exponential
receiving density r_ell(v)=ell^(-d)r_1(v/ell), with all polynomial
moments and bounded relative first/second derivatives. This is a
literal receiving subkernel on a bounded departure-velocity set:
the polynomial stable lower tail dominates every such fixed
exponential density, as in CBR3/FSR1.

Fix R>=1 and a finite age horizon A. Let N^R count increments |w|>R,
and let

    kappa_a=integral_(|w|>R) k_a(w)|w|^(-d-sigma)dw
             <=C_(d,sigma) Lambda R^(-sigma)=:kappa_*.

The bounded nonnegative stochastic exponential

    L_a=exp(integral_0^a kappa_r dr) 1_(N^R_a=0)

is a true martingale, with L_0=1 and L_a<=exp(A kappa_*).
Under dQ_R=L_A dP the small-jump compensator is unchanged and the
large-jump compensator vanishes. Removing this EVEN increment set
introduces no velocity drift. Thus V-V_0 is a bounded-jump martingale
with quadratic-variation rate at most C Lambda R^(2-sigma).
The usual localized martingale moment estimates, using
integral_(|w|<=R)|w|^m nu(dw)<infinity for every m>=2, give every
polynomial velocity moment on [0,A].

Conditional martingality E[L_A|F_0]=1 preserves the entire initial
product law mu(dx,dI) tensor r_ell(v)dv. Moreover Q_R is absolutely
continuous with bounded density relative to the original cohort.
Consequently any dt times P-a.e. identity I=chi(t,X_t) is inherited
by Q_R. This is an auxiliary truncated law, not an assertion that the
original full stable law has finite second moments or that its exact
profile martingale is unchanged by the tilt.

## MSP2. Spatially smoothed conditional moments

Work under Q_R, or more generally any conservative kinetic law with
zero velocity drift and sufficiently many finite velocity moments.
Fix epsilon>0 and convolve only position with the Gaussian density
gamma_epsilon of covariance epsilon^2 times the identity. Write

    p_i(a,x)=E[1_(I=i) gamma_epsilon(x-X_a)],
    p=p_0+p_1,  b=p_1/p,  v_b=b(1-b).

All the following conditional moments are given the observation
O_a=X_a+epsilon G, with an independent standard Gaussian G:

    u=E[V|O_a=x],
    c=Cov(I,V|O_a=x),
    Theta=E[(V-u) tensor (V-u)|O_a=x],
    Xi=E[(I-b)(V-u) tensor (V-u)|O_a=x].

Let j_i and P_i denote the same convolutions of 1_(I=i)V and
1_(I=i)V tensor V. Put j=j_0+j_1=pu and P=P_0+P_1.
Zero velocity drift gives the exact weak moment identities

    partial_a p_i+div j_i=0,
    partial_a j_i+div P_i=0.                         (MSP2.1)

No second-moment source occurs in the SECOND equation; it would
first occur in the evolution equation for P_i. Spatial convolution
commutes with these equations, even for a past-dependent coefficient.

For fixed epsilon the Gaussian derivative bounds and the velocity
moments justify the integrations below. One can first regularize the
perspective p_1^2/p, localize in x, use (MSP2.1), and then remove the
regularization. For example

    integral (partial_a p_1-b partial_a p)^2/p
                                  <=C epsilon^(-2) E|V|^2,
    ||partial_a^2 p_i||_(L1)<=C epsilon^(-2)E|V|^2.

The first bound follows by conditional Cauchy--Schwarz applied to
the Gaussian score, and the second from
partial_a^2 p_i=partial_j partial_k(P_i)_(jk).
Higher velocity moments similarly justify the expanded conditional-
moment terms. The identities hold at least as weak second derivatives
in age and at almost every age; continuity of smoothed moment measures
also gives the stated one-sided birth expansion.

## MSP3. Exact first and second binary-risk identities

Define the spatial Bayes risk

    D_epsilon(a)=integral p b(1-b)dx.

With Du denoting the matrix (partial_j u_i), one has

    D_epsilon'(a)=-2 integral p c.dot grad b dx,       (MSP3.1)

and, with all terms evaluated at the same age,

    D_epsilon''(a)=2 integral [
          p grad b.dot Theta grad b
        + 2p ((Du)c).dot grad b
        - p Xi:D^2 b
        - (div(pc))^2/p ]dx.                         (MSP3.2)

Here ':' is matrix contraction. In one spatial dimension this is

    D_epsilon''=2 integral [p theta b_x^2
                  +2pc u_x b_x-p d b_xx-((pc)_x)^2/p]dx,

where d=Cov(I,(V-u)^2|O_a).

Proof. The tag mass is constant, so D=E I-integral p_1^2/p.
Differentiating this perspective twice gives, if q=p_1,

    (integral q^2/p)''
      =2 integral (q_a-b p_a)^2/p
         +integral [2b q_aa-b^2 p_aa].

Use q_a-bp_a=-div(pc)-p u.dot grad b, and use (MSP2.1) twice.
Two spatial integrations by parts give

    2 integral [ (div(pc)+p u.dot grad b)^2/p
       +(P_1-bP):D^2 b-P:(grad b tensor grad b)].

Now P=p(u tensor u+Theta) and
P_1-bP=p(Xi+u tensor c+c tensor u). The u tensor u terms cancel.
The remaining transport cross terms integrate to
-2p((Du)c).dot grad b. Negating yields (MSP3.2).

## MSP4. What binary weighting removes, and what remains

Let u_i and Theta_i be the two conditional means and covariances
given the tag as well as O_a, and write Delta u=u_1-u_0. Then

    c=v_b Delta u,
    Theta=(1-b)Theta_0+b Theta_1
                         +v_b Delta u tensor Delta u,
    Xi=v_b[Theta_1-Theta_0
                  +(1-2b)Delta u tensor Delta u].     (MSP4.1)

Thus the variance-contrast flux in (MSP3.2) is genuinely weighted
by binary ambiguity. Nevertheless it does not cancel. The source
of that contrast is visible already in the next moment equation.
For instance in d=1, let

    A_2(a)=integral_(|w|<=R) w^2 k_a(w)nu(dw).

The exact smoothed equation is

    partial_a P_i+partial_x Q_i=S_i,
    Q_i=E[1_(I=i)V^3 gamma_epsilon(x-X)],
    S_i=E[1_(I=i)A_2 gamma_epsilon(x-X)].             (MSP4.2)

At a symmetric centered product birth, Q_i(0)=0. If the bracket
source has a right trace at birth, then

    partial_a Xi(0,x)=[S_1(0,x)-b(0,x)S(0,x)]/p(0,x)
                    =Cov(I,A_2(0)|O_0=x).           (MSP4.3)

Without that extra trace, (MSP4.2) is the applicable integrated
statement. Even a common-state coefficient can have a nonzero
blurred covariance in (MSP4.3), because the observation mixes
different underlying positions. It is not an independent noise
coefficient that can be factored out of the posterior.

There is also no algebraic cancellation obtained just by replacing
the quadratic binary risk with another scalar posterior entropy.
For Phi in C^3([0,1]) and E_Phi=integral p Phi(b), the same calculation
gives

    E_Phi''=integral Phi''(b)[
          (div(pc))^2/p-p grad b.dot Theta grad b
          -2p((Du)c).dot grad b+p Xi:D^2 b]
        +integral p Phi'''(b) Xi:(grad b tensor grad b). (MSP4.4)

The Hessian flux persists for every nonaffine Phi. This observation
does not rule out a useful estimate using additional kinetic
structure. It identifies the term that such an estimate must pay.

## MSP5. The valid finite-moment birth curvature

At the centered product birth of MSP1,

    j_i(0)=0,  P_i(0)=Theta_r p_i(0),
    u(0)=c(0)=Xi(0)=0,  Theta(0)=Theta_r.

Consequently

    D_epsilon'(0)=0,
    D_epsilon''(0)=2 integral p grad b.dot Theta_r grad b dx.
                                                               (MSP5.1)

For an isotropic receiver with variance theta_r in each coordinate,
this is 2 theta_r integral p|grad b|^2. It is positive when both
spatial tagged measures are nonzero and not proportional; Gaussian
convolution is injective and a zero gradient would make them
proportional. In particular it is positive for two nontrivial
mutually singular spatial tags.

This is a fixed-epsilon birth statement. No uniform positive-age
remainder as epsilon tends to zero follows from (MSP5.1). Terms in
(MSP3.2), especially Xi:D^2b, are still present at positive age.

## MSP6. Exact additive stable diagnostic: a missing tail term

Return now to the FULL stable law, with additive multiplier A>0,
and let the fresh product receiver be centered with covariance
Theta_r. To make every expansion completely transparent, one may
take two distinct initial spatial atoms with positive tag masses;
their fixed-epsilon Gaussian densities have smooth bounded logistic
posteriors. Denote those densities at age zero by p_i and p=p_0+p_1.

The actual additive kinetic law has the exact spatial representation

    X_a=X_0+aV_0+W_(tau(a)),
    tau(a)=A a^(1+sigma)/(1+sigma),                  (MSP6.1)

where W is an independent symmetric sigma-stable process with
generator A_sigma in x normalized by nu(dw)=|w|^(-d-sigma)dw.
Indeed the stable characteristic exponent of
integral_0^a(a-r)dL_r is A integral_0^a(a-r)^sigma dr times the
unit stable exponent. This calculation uses independent additive
increments and is not imposed on a general controlled law.

Set

    F_r=integral p grad b.dot Theta_r grad b dx,
    E_sigma=integral p(x) integral
                      [b(x+w)-b(x)]^2 nu(dw)dx.       (MSP6.2)

The second quantity is the nonnegative derivative of binary risk
under the common additive stable spatial semigroup. To check it,
differentiate integral p_0p_1/(p_0+p_1), move A_sigma onto b^2
and (1-b)^2, and use
A_sigma(b^2)=2b A_sigma b+integral(delta_w b)^2 nu(dw).
The two linear terms cancel exactly. E_sigma>0 for a nonconstant b.

Convolving the fixed-epsilon source first by the law of aV_0 and
then by the stable law at tau(a) yields the small-age expansion

    D_epsilon(a)=D_epsilon(0)+a^2 F_r
       +[A/(1+sigma)]a^(1+sigma) E_sigma
       +o(a^2+a^(1+sigma)).                          (MSP6.3)

One rigorous route is the L1 expansion of the smooth initial
densities under each convolution. The centered receiver contributes
(a^2/2)Theta_r:D^2p_i; the stable semigroup contributes
tau(a)A_sigma p_i. The risk perspective is differentiable in these
directions, with bounded first derivatives on the nonnegative
quadrant, and its derivatives give precisely (MSP6.2).

Therefore:

- If 0<sigma<1, the positive stable term has order a^(1+sigma)
  before a^2. The right second-order difference quotient diverges
  to +infinity whenever E_sigma>0; no finite formula (MSP5.1)
  applies to this full stable example.
- If sigma=1, the second-order coefficient has the additional
  term (A/2)E_1, so the second derivative, where stated in the
  ordinary sense, is 2F_r+A E_1.
- If 1<sigma<2, the additive example has the ballistic leading
  second-order coefficient F_r. This does not license the
  finite-moment hierarchy at positive ages: its velocity second
  moment is still infinite immediately after birth.

Thus merely choosing an all-moment receiving density does not
justify applying the finite-moment pressure identity to the original
stable descendants. MSP1 pays that issue by an explicit law change;
the original-law ballistic risk comparison in the companion note
avoids the change instead.

## MSP7. Exact remaining obligation and dependencies

The identity retains binary weighting but leaves both the variance-
contrast Hessian flux and the negative squared divergence of the
tagged flux. No sign or integrable upper bound paying these terms
for the sharp family has been established. Positive birth curvature
alone does not propagate the finite CBR source budget into FSR's
positive-age reveal rectangle.

Exact input versions:

- CBR, `binary_curvature_budget_and_fresh_receiver.md`, blob
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- FSR, `binary_first_source_sharp_age_rate.md`, blob
  `6fb7eaad472123708ea8e09d8c73de2dd1147381`.
- OLU, `binary_original_law_spatial_tag_upgrade.md`, blob
  `dff516979027fa63cb85d0d789f7e5fd17514f06`.

MSP1--6 are calculations from the displayed actual martingale
characteristics. They do not use a uniqueness theorem, a common
Markov transition law, or an unproved density theorem.
