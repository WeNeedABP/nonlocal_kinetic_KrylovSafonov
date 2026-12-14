# A small positive floor preserves the rare-feature obstruction

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **PFR38**, version 1.
Status: proved static optimized-source, Fisher and full-current estimates;
independent audit requested. This is not an actual native history.

## 1. Scope and exact objects

Keep NPC38's two physical sheets, sources z_0=0,z_1=a, unit physical
direction L, fixed true rare-sheet cutoff chi, and Gaussian Gamma=pI.
NPC38 is `reserve_near_parallel_positive_complement_current.md`,
blob `94e77d41bdaacee6776376c8de942e4a1ed769cf`. Write

    k=p^(-a0), 0<a0<1, w_0=1/k, w_1=1-1/k,
    mu=w_0 delta_0+w_1 delta_a,
    v(z)=sqrt(delta^2 chi(z)^2+epsilon),
    0<epsilon<=delta^2, delta^2+epsilon<1.

Here epsilon is a positive regularization parameter, not the rare
mass w_0. On the rare plateau v_0=sqrt(delta^2+epsilon), and on the
entire common physical sheet v_1=sqrt(epsilon). The cutoff equals
one for |h|<=R and zero for |h|>=2R on the rare sheet, with R>=2.
Every receiving value is retained.

Let s_0,s_1 be the actual same-prior QSE optimized source amplitudes,
with their canonical receiving continuation. Use c=(k+1)/k, m=2/p.
If epsilon/delta^2 tends to zero, then

    s_0/delta ->1/(1+D),   D=exp(-|a|^2/2),
    p V_floor/delta^2 ->(a.L)^2 D/(1+D)^2>0.          (1)

For every uniformly bounded even physical row and 0<sigma<2,

    |Physical_floor|
       <=C(delta^2+k epsilon) I_sigma(p)
                            +C delta^2 R^(-sigma),  (2)
    k Energy_floor<=C delta^2 R^(-sigma),             (3)

where I_sigma(p) is 1 for sigma<1, log(e/p) for sigma=1, and
p^(1-sigma) for sigma>1. For W centered Gaussian of variance B/k,
with fixed B>0,

    |E_W Physical_floor|
       <=C(delta^2+k epsilon)/sqrt(k)
                              +C delta^2 exp(-c kR^2),
    k E_W Energy_floor<=C delta^2 exp(-c kR^2).        (4)

Choosing delta^2=p^r and epsilon=p^q with q>r+a0 makes
k epsilon=o(delta^2), while log(1/epsilon)=q log(1/p).

## 2. Quantitative stability of the actual rare optimum

Set K_j=K_(pI)(.-z_j), P=w_0K_0+w_1K_1, and

    A_j=int P^(1-p)(w_jK_j)^p.

For every source trial 0<=s_j<=v_j, concavity of the power p gives

    A_0s_0^2
      <=int P^(1-p)(w_0s_0^mK_0+w_1s_1^mK_1)^p
      <=A_0s_0^2+A_1s_1^2.                          (5)

Since kw_0=1, the isolated rare-source quadratic minimum is at
s_*=v_0/(1+A_0). The complete objective is bounded below by
A_0s_0^2+(v_0-s_0)^2. The trial (s_*,v_1) has zero common-source
penalty and objective at most this scalar minimum plus A_1 epsilon.
As A_1<=1, strict quadratic convexity gives at the actual optimizer

    (1+A_0)|s_0-s_*|^2<=epsilon.                     (6)

The common amplitude satisfies 0<s_1<=sqrt(epsilon). No source
was independently reset in the current; (6) estimates the actual
simultaneous optimizer.

The exact Gaussian affinity bounds are

    w_0^p w_1^(1-p) exp[-(1-p)|a|^2/2]
       <=A_0
       <=w_0+w_0^p w_1^(1-p)exp[-(1-p)|a|^2/2].      (7)

The lower estimate uses P>=w_1K_1. The upper uses subadditivity of
the power 1-p and the explicit Gaussian affinity integral. Since
w_0=p^a0 and p log(1/p) tends to zero, A_0->D. With (6), this
proves the first limit in (1).

## 3. Fisher remains concentrated at common outputs

Write A=w_0s_0^mK_0+w_1s_1^mK_1, R=A/P,
theta=w_0K_0/P, eta=w_0s_0^mK_0/A. The physical score is

    DlogR=-(a.L)(eta-theta)/p,                        (8)

up to the immaterial orientation convention. On outputs
y=a+sqrt(p)X with X in any fixed Gaussian ball, theta tends uniformly
to zero. The ratio of common to rare colored terms is at most

    C k (epsilon/s_0^2)^(1/p)
             exp[|a|^2/(2p)+a.X/sqrt(p)].             (9)

Because epsilon/delta^2 tends to zero and (6) holds,
log(epsilon/s_0^2) tends to minus infinity. Thus (9) tends uniformly
to zero on every fixed ball, and eta tends to one. There also

    R(y)^p/delta^2 ->D/(1+D)^2.

The base Gaussian output density tends in the X coordinates to the
standard Gaussian density. First integrate on a fixed ball and then
enlarge it to obtain the lower limit for pV_floor/delta^2 in (1).
For the matching upper bound, |eta-theta|<=1 and (5) give

    p V_floor/delta^2
      <=c(1-p)(a.L)^2[A_0s_0^2+A_1epsilon]/delta^2.

Its limit is the same. No uniform floor bound or deleted Gaussian
tail is used in this passage.

## 4. Uniform derivative bounds on the true source plateaus

For two Gaussian mixtures with centers 0 and a and covariance pI,
independently of the colored amplitudes,

    |DlogR|<=C/p,        |D^2logR|<=C/p^2.            (10)

The first follows from (8); the second is the difference of two
Bernoulli posterior variances times (a.L)^2/p^2. Differentiation
inside B=K_(pI)*(R^(p-1)), retaining the conditional variance in
its second logarithmic derivative, consequently gives

    |DlogB|<=C/p,        |D^2logB|<=C/p^2.            (11)

For each fixed positive epsilon the needed integrals are finite.
The normalized bounds are uniform as epsilon decreases.

On a source plateau v=v_j is constant. Set t=s/v_j and
ell=log(B v_j^(m-2)/k). The canonical equation is
t+exp(ell)t^(m-1)=1. With D_t=t+(m-1)(1-t),

    (log t)'=-A(t)ell', A(t)=(1-t)/D_t,
    A'(t)=-1/D_t^2,
    (log t)''=-A(t)ell''-t A(t)(ell')^2/D_t^2.

Since D_t>=1 and A(t)<=1/(m-1)<=Cp, (11) yields

    |s'|<=C v_j,        |s''|<=C v_j/p.               (12)

No lower bound on t,v_j or epsilon is used. These bounds also
hold for r=v_j-s. Since 0<=R^p<=delta^2+epsilon, (10) gives for
J=K_(pI)*(R^p)

    |J'|<=C(delta^2+epsilon),
    |J''|<=C(delta^2+epsilon)/p.                      (13)

Insert these in the exact canonical Euler test

    Psi=c[(1-p)J+p k s(v-s)+k(v-s)^2].               (14)

Using kw_0=1 and v_1^2=epsilon gives on the fixed source plateaus

    sum_j w_j |Psi_j'|<=C(delta^2+k epsilon),
    sum_j w_j |Psi_j''|<=C(delta^2+k epsilon)/p.       (15)

At every physical receiver v is at most v_0 on the rare sheet and
equals v_1 on the common sheet. Thus 0<=s<=v and the bound on J
also give globally

    sum_j w_j |Psi(z_j+hL)|<=C(delta^2+k epsilon).    (16)

Taylor's formula, the first derivative bound, and (16) imply

    sum_j w_j |Psi(z_j+hL)+Psi(z_j-hL)-2Psi(z_j)|
      <=C(delta^2+k epsilon)min{|h|^2/p,|h|,1}.       (17)

For |h|<=1 use the plateaus of radius R>=2; for larger marks use
the global bound. No extension of a local derivative estimate into
the true far collar is assumed.

## 5. Full material, energy, stable and Gaussian integrals

On |h|<=R the native material increment vanishes at both original
sources. At the common source it vanishes on its entire physical
sheet. At the rare source its coefficient is at most 2c k v_0,
its increment is at most delta, and its original mass is 1/k.
Hence its complete receiving tail is bounded by
C delta^2 R^(-sigma), since epsilon<=delta^2. The identical support
observation gives the native energy estimate (3).

Integrate (17) against the full stable density |h|^(-1-sigma),
splitting radii at p and one. This gives exactly I_sigma(p).
An arbitrary bounded even physical row is controlled before
integration by the paired absolute bound. This proves (2), with
all singular small marks and infinite receiving tails retained.

For W of variance B/k, use the bound in (17) by |h| and
E|W|<=C/sqrt(k). The material and energy tails have Gaussian
probability at most C exp(-c kR^2). This proves (4).

## 6. Label identification for the regularized native gray construction

Interpret the positive near-unit complement as original v_0,
namely v_0=sqrt(1-delta^2 chi^2), and take original v_1=0.
The original quadratic gray field is g=delta^2 chi^2 and its
prior mean is delta^2/k. The ADDED regularized gray feature is
sqrt(g+epsilon), precisely the slot analyzed here.

Divide these features by sqrt(1+epsilon) to obtain the GEL exact
square partition. QSE two-homogeneity multiplies every value,
completed current, energy and Fisher by 1/(1+epsilon), leaving
the conclusions unchanged. NPC38 applies to the original near-unit
component after the same normalization.

The large Fisher in (1) therefore belongs to the added gray slot,
not to the original near-unit native component. A static countertest
can retain small original gray and positive regularization.
Actual source-feasible temporal realization is a separate unproved
obligation; none of these calculations refutes the PDE estimate.
