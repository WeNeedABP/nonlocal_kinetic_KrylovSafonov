# Compensated centered risk and its genuinely signed source

Date: 2026-11-15 UTC. Author: /root/lag_flux. Abbreviation: **CCR**, version 1.
Status: proved finite compensation identity and exact current; an explicit
Cauchy calibration disproves positive-source monotonicity of this functional.
This is not a PDE counterexample and does not resolve the target.

This note follows NCD v1, Git blob
e4e6ca1c76dbb39b1dc7b9ac3211eaeaa1db77e0, and KCO v2,
7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e.
Their complete kernel, finite-log-moment, and same-posterior conventions
are retained. The purpose is to test whether NCD's prior-variance term
can be combined with its signed source to recover a useful positive risk.

## 1. A positive finite compensation

Let mu be the finite marked center measure of NCD, with bit I, mass m>0,
center c=mu(I)/m, variance V=mu[(I-c)^2], and finite logarithmic moment.
Write D_a for NCD's centered discrimination and B_a for its same-posterior
stable-face loss. For 0<a<b define

    L_(a,b)(mu)=log(b/a)V(mu)+D_b(mu)-D_a(mu).

NCD8 immediately gives the finite positive identity

    L_(a,b)(mu)=int_a^b B_r(mu)dr/r >=0.                 (CCR1)

It also has a useful finite-band description. Put
K_A=K_a-K_b=int_a^b p_r dr/r, and form the three output moments
(p_A,n_A), (p_b,n_b), (p_a,n_a) under the SAME mu. Their posteriors are
u_A,u_b,u_a, respectively. Since K_A has total mass log(b/a), its ordinary
Brier risk R_A is finite. Pointwise perspective algebra gives

    D_A+D_b-D_a
      =int [p_A p_b/(p_A+p_b)](u_A-u_b)^2,
    D_A=log(b/a)V-R_A.

Consequently

    L_(a,b)=R_A+int [p_A p_b/(p_A+p_b)](u_A-u_b)^2.     (CCR2)

All terms in CCR2 are finite and nonnegative. Thus CCR1 is not being
defined by an unexplained subtraction of infinite uncentered risks.
The extra term is the actual posterior mismatch when the finite band
is merged with the upper critical kernel.

This functional differs from the Nov13 UFE prior-mixture difference:
here the prior is fixed and the compensation uses two critical
reference kernels. No UFE source or current conclusion transfers.

## 2. The exact positive-source derivative is a signed difference

For a positive finite source beta with finite logarithmic moment,
NCD12 and the elementary variance derivative

    partial_beta V = int (I-c)^2 dbeta

give

    partial_beta L_(a,b)
      =int beta(ds,dI) int
        [K_a(F-s)(I-u_a(F))^2
                         -K_b(F-s)(I-u_b(F))^2]dF.     (CCR3)

The two terms in brackets are integrated as ONE finite difference.
The prior-variance contributions cancel exactly because
int(K_a-K_b)=log(b/a). NCD's absolute source-variation bounds justify
this cancellation and differentiation. In particular, adding the
prior-variance term has not restored the original positive Brier
source test.

Equivalently, at positive floors and for the atomic calibration below,

    partial_beta L_(a,b)
          =int_a^b partial_beta B_r dr/r.              (CCR4)

The source derivative in CCR3 can be strictly negative, even when
beta contains equal positive masses of both bits. The next two
sections give a full-tail analytic proof.

## 3. An explicit one-dimensional Cauchy calibration

Take d=sigma=1 and the exact Cauchy kernels

    p_a(x)=a/[pi(a^2+x^2)],
    K_a(x)=arctan(|x|/a)/(pi |x|),
    K_a(0)=1/(pi a).

Use the compact prior and positive source

    mu=(1/10)delta_(-1,0)+(1/10)delta_(0,0)+delta_(1,1),
    beta=delta_(-1,0).                                (CCR5)

Here a pair (s,i) specifies spatial center s and immutable bit i.
Normalization of mu is unnecessary: all risks are homogeneous,
and the directional derivative is unchanged by scaling mu.

For any finite positive atomic prior write
p=K_a*mu, u=(K_a*(I mu))/p and
C_a=p_a*(I mu)-u(p_a*mu). Direct differentiation of B_a gives

    partial_beta B_a
      =int [p_a(F+1)u(F)^2
                     +2 K_a(F+1) C_a(F)u(F)/p(F)]dF.  (CCR6)

The sign of the second term is not prescribed. It is the refitting
term for the actual posterior u of K_a, rather than the posterior
of p_a.

We now evaluate the sign without relying on numerical quadrature.
For fixed non-atomic F,

    K_a(F-s) -> 1/(2|F-s|),
    p_a(F-s)/a -> 1/[pi(F-s)^2].

Let s_j=(-1,0,1), m_j=(1/10,1/10,1), and i_j=(0,0,1), and define

    P(F)=sum_j m_j/|F-s_j|,
    u_0(F)=[1/|F-1|]/P(F),
    C_0(F)=sum_j m_j(i_j-u_0(F))/(F-s_j)^2.

Then

    lim_(a->0) (partial_beta B_a)/a
       =(1/pi)int f(F)dF,                             (CCR7)
    f(F)=u_0(F)^2/(F+1)^2
                   +2u_0(F)C_0(F)/[|F+1|P(F)].

Here is a domination proof, including every tail. Near a pure-color
atom s_j, its own critical kernel has size comparable to
1/(a+|F-s_j|), while all other kernels stay uniformly bounded.
Thus |i_j-u(F)|<=C(a+|F-s_j|). The local singular term of C_a/a is
at most C/(a+|F-s_j|). Near the source atom, K_a(F+1)/p is bounded
and u=O(a+|F+1|), so both terms of CCR6 divided by a are bounded.
Near either other atom, K_a(F+1)/p=O(a+|F-s_j|), which again pays
the possible singular term. Away from those three fixed small
neighborhoods the functions converge uniformly on compact sets.
For |F| large, K_a(F+1)/p is uniformly bounded and
|C_a(F)|/a+p_a(F+1)/a<=C/F^2, for 0<a<=1.
This gives an integrable majorant and proves CCR7 by dominated
convergence. No mass at infinity or at the atoms was discarded.

On the two exterior intervals, all three distance signs agree.
Differentiating u_0 there shows

    f(F)=-partial_F [u_0(F)^2/(F+1)].

The integral on (-infinity,-1) is zero, and the integral on
(1,infinity) is 1/2. On the two remaining intervals ordinary
rational simplification gives

    f(F)=100F(14F^3+9F^2-5F-2)/(10F^2+11F-1)^3,
                                                   -1<F<0,
    f(F)=100F(16F^3+17F^2+F-2)/(8F^2+11F+1)^3,
                                                    0<F<1.

Partial fractions, or differentiation of their rational-log
antiderivatives, gives

    I_-:=int_(-1)^0 f(F)dF
       =-2900/25921
         +(53600 sqrt(161)/4173281)
            log[((sqrt(161)-11)(sqrt(161)-9))
                        /((sqrt(161)+11)(sqrt(161)+9))],

    I_+:=int_0^1 f(F)dF
       =-8639/15842
         +(20000 sqrt(89)/704969)
            log[((27-sqrt(89))(11+sqrt(89)))
                        /((27+sqrt(89))(11-sqrt(89)))].

These exact expressions already prove a negative sign using coarse
elementary bounds. Since 12<sqrt(161)<13, the first logarithm's
argument is below 1/60; its logarithm is below -4. Its positive
coefficient exceeds 3/20, and 2900/25921>1/10. Hence I_-<-7/10.

For the second expression, sqrt(89)<19/2. The displayed logarithm's
argument is increasing in its square-root variable and at 19/2 is
1435/219<7. Its logarithm is therefore below 2. Its coefficient is
less than 27/100, while 8639/15842>54/100. Hence I_+<0.
(The elementary inequalities exp(4)<60 and exp(2)>7 follow
immediately from the exponential series, for example exp(1)<11/4.)

Therefore

    lim_(a->0) (partial_beta B_a)/a
       =(I_-+I_++1/2)/pi < -1/(5pi).                (CCR8)

There exists a positive a_0 such that partial_beta B_a<0 for
every 0<a<=a_0. Combining this with CCR4 proves

    partial_beta L_(a,b)<0
                  for EVERY 0<a<b<=a_0.             (CCR9)

Thus the failure is not tied to a single numerically chosen age
or to a narrow band. A direct floating-point quadrature gave
I_- approximately -0.830996 and I_+ approximately -0.053094;
those numbers motivated the calculation but are unnecessary
for the proof.

## 4. Equal positive source masses of both colors do not fix the sign

Fix any pair 0<a<b<=a_0 from CCR9. Add to mu a translated copy,
a distance R to the right, with both bits reversed. Add the same
translated, bit-reversed copy to beta. The resulting beta has
exactly one unit of each bit. All supports are compact for each
fixed finite R.

As R tends to infinity, the source derivative for either copy
converges to the derivative in CCR9. Here is a full-tail
justification at each r in [a,b]. Formula CCR6 has an analogous
form for either source atom. Since that same source atom has
positive mass in the prior,

    K_r(F-s_source)/p(F) <= 1/m_source.

The first term is dominated by the probability density centered
at the source. In the refitting term, decompose C_r into its
finitely many original atomic contributions. For atoms in the
same cluster, the added cluster's K_r and p_r values vanish
pointwise, and their own p_r densities dominate the integrals.
For atoms in the translated cluster, translate the integration
variable with that cluster: the source ratio K_r(F-s_source)/p(F)
tends to zero, is bounded as above, and the translated p_r density
is an integrable majorant. All posterior residuals are bounded
by one. The same bounds are uniform for r in the compact interval
[a,b], so dominated convergence also applies to dr/r in CCR4.

The two limiting derivatives are equal by bit-reversal symmetry
and both are strictly negative. For sufficiently large finite R,
the derivative for this balanced source is strictly negative.
This disproves an inference from positive compact source masses
of both colors alone to a positive CCR source floor.

This is a static experiment calibration. It does not assert that
these atoms and source times arise from the native PDE population,
nor that the actual source geometry and its velocity product can
be replaced by this example. Any additional native chronological
property would require its own proof.

## 5. The complete kinetic current of the compensation

Use the same original population M_t, product birth source B_t,
Student ground g(V), original increment-even row q, and fixed
epsilon as NCD. At t=T-tau let S=X+tau V+epsilon Z and let the
two spatial reference ages be a(tau),b(tau), with 0<a<b.
Every posterior in this section belongs to its own critical
kernel, but the underlying marked parent measure is the same.

Define the finite source test

    Phi_I(S)=int [K_a(F-S)(I-u_a(F))^2
                              -K_b(F-S)(I-u_b(F))^2]dF,

and the full original currents

    J_L=-E_(M_t,Z) L_q^V[g(V)Phi_I(X+tau V+epsilon Z)],
    S_L= E_(B_t,Z) g(V)Phi_I(X+tau V+epsilon Z).

The finite-log-moment and derivative arguments in NCD justify
these paired-small and full-large expressions at positive
reference floors. Equivalently, they are the exact linear
combination of the two NCD currents and the ordinary variance
current. No physical receivers or coefficient marks are changed.

The actual characteristic derivative is

    partial_tau L_(a,b)
      =J_L-S_L+(b'/b)B_b-(a'/a)B_a.                 (CCR10)

Indeed, differentiating the explicit log(b/a)V term cancels
both prior-variance terms from the two age derivatives. The
explicit center derivative cancels as in NCD, and the native
ballistic part cancels the derivative of S exactly.

For the natural shrinking-upper-scale test

    a=A tau^(sigma+1),      b=B tau^sigma,

on the range A tau<B, CCR10 becomes

    partial_tau L_(a,b)
      =J_L-S_L+sigma B_b/tau-(sigma+1)B_a/tau.       (CCR11)

The terminal ground has disappeared, but a genuine positive
upper-reference face is present. Neither J_L nor S_L is the
old nonnegative squared-loss test. In particular RKP's one-sided
kernel bound cannot simply be multiplied by Phi_I and imported.

For fixed finite priors whose distinct atoms each have a single
bit, both a,b tending to zero remove the logarithmic divergence:
each D_r-V log(1/r) has a finite limit, so its common finite part
cancels as a,b tend to zero. To verify the limit, split disjoint
fixed balls around the finitely many atoms. On each ball the
centered perspective density differs from
mu_j(I_j-c)^2 K_r(F-S_j) by a uniformly bounded function with a
pointwise limit. The integral of this last critical kernel is
log(1/r) plus a convergent finite part: write it as
int_r^infinity P_t(ball)dt/t and use the stable small-time tail
and large-time density bounds. Outside the balls, centered
tail cancellation bounds the discrimination density by
C(1+|F|)^(-d-2), and dominated convergence applies.
This is only a calibration of endpoint behavior.
No uniform native fine-prefix theorem for CCR is proved here.
The actual source sign, current, and upper face in CCR11 must all
be handled before that endpoint observation can support a target
argument.

## Conclusion and next executable action

The prior-variance compensation gives a positive finite potential
and removes an explicit logarithmic divergence. It does not
restore a positive balanced-source mechanism: CCR8--9 and the
two-cluster construction give a full-tail analytic failure of
that generic inference. The exact current also keeps the real
moving upper-age face.

A further use of CCR would require a genuinely native signed
estimate combining S_L, J_L, and sigma B_b/tau, with an independently
proved fine budget. The next productive use of these identities
is to test such a combined estimate on the original population;
replacing S_L by its positive Brier counterpart is not permitted.

