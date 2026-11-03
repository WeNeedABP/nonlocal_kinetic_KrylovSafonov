# The original profile has a quantitative immutable-label trace on killed pressure

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.
This result applies at every 0<sigma<2 to the unchanged actual full row.
It uses a genuine velocity exit only as a test-population cutoff. It pays
the original continuous profile's error on pressure tubes, including their
possible singular limits. It does not estimate an inverse velocity gap.

## PET1. Actual pair, bounded test, and statement

Let (X,V,I,M) and (X',V',I',M') be two independent copies of the original
sharp-law construction on [0,T]. Here X'=V in the physical convention,
the velocity row is increment-even with the full stable upper bound,
I is an initial binary label, and M is the ORIGINAL square-integrable
martingale. Set

    e=M-I,        e'=M'-I',
    L=E|M_T-I|^2, L'=E|M'_T-I'|^2,
    D=X-X',       W=V-V'.

The martingale e need not have zero initial value; initial discrepancy is
included in L. Doob and the martingale square identity give

    E sup|e|^2<=4L,       E[M]_T<=L,

and likewise for the other copy. The notation [M] includes any continuous
quadratic variation; none is silently discarded in the proof.

Fix R above the initial velocity support and use the genuine strict exit

    tau_R=inf{t: |V_t|>R or |V'_t|>R},

with tau_R=infinity if there is no exit. Choose a smooth bounded odd
psi_R equal to v on [-R,R], supported in [-2R,2R], with the standard
scaled derivative bounds, and put

    Z_t=psi_R(V_t)-psi_R(V'_t)=N_t+integral_0^t a_s ds.

There is a structural constant C such that

    |Z|<=C R=:B_R,     |a|<=C Lambda R^(1-sigma)=:A_R,
    d<N>_t<=C Lambda R^(2-sigma)dt=:G_R dt.           (PET1.1)

This is the ordinary bounded-test generator and bracket estimate. The
full row is retained, including its large jumps; no moment of a velocity
overshoot is needed. Before tau_R, Z=W.

For every nonnegative smooth probability density g on R,

    E integral_0^(T wedge tau_R) g(D_t)W_t^2
                                  [|e_t|^2+|e'_t|^2]dt
       <=C [B_R+T A_R+sqrt(T G_R)](L+L').            (PET1.2)

The same conclusion holds for nonnegative compact smooth g, with an
additional factor ||g||_1. Constants do not depend on the spatial
smoothing width. The exit-time value is immaterial in the dt integral;
all actual endpoint and overshoot values remain in the proof.

## PET2. Product proof with all quadratic and jump terms retained

Let F(y)=integral_(-infinity)^y g(z)dz, so 0<=F<=||g||_1 and
dF(D_t)=g(D_t)W_t dt. First consider the e term and localize all stochastic
integrals before stopping at T wedge tau_R. The product formula for
F(D) Z e^2 has continuous transport term

                      g(D)W^2 e^2 dt

before the exit. Its other finite-variation terms are

    F e_-^2 a_t dt,
    F Z_- d[M]_t,
    2F e_- d[N,M]_t,
    F sum_(jumps at t) Delta N_t (Delta M_t)^2.       (PET2.1)

The remaining terms are localized stochastic integrals. Formula PET2.1
is the exact product expansion: d(e^2)=2e_- dM+d[M], and

    d[Z,e^2]=2e_- d[N,M]+sum Delta N (Delta M)^2.

There is no bracket with F(D), which is continuous finite variation.
The bounded-test martingale N has no continuous martingale part in the
actual kinetic setting; the displayed bracket inequality would also pay
one if present.

The two endpoint terms are bounded in expectation by
C B_R ||g||_1 L, using E sup|e|^2<=4L. The drift term costs at most
4 T A_R ||g||_1 L. The second finite-variation term costs
B_R ||g||_1 E[M]_T<=B_R ||g||_1 L. Since |Delta N|=|Delta Z|<=2B_R,
the last jump-square term costs at most 2B_R ||g||_1 L.

For the cross bracket, pathwise quadratic-variation Cauchy--Schwarz,
followed by expectation Cauchy--Schwarz and predictable compensation,
gives

    E integral |e_-| d|[N,M]|
      <=[E integral e_-^2 d[N]]^(1/2) [E[M]_T]^(1/2)
      =[E integral e_-^2 d<N>]^ (1/2) [E[M]_T]^(1/2)
      <=2 sqrt(T G_R) L.                            (PET2.2)

The middle equality concerns the nonnegative predictable e_-^2 weight;
localization and monotone convergence justify it even before global
integrability has been established. Thus all terms on the right have a
uniform bound. The left transport integrand is nonnegative. Fatou removes
the stochastic localization and proves PET1.2 for e. Applying the same
argument to e' and adding proves the stated result.

In particular, the actual post-exit endpoint Z_(tau_R)e_(tau_R)^2 is kept.
Its bounded Z factor and original martingale square budget pay it. No
replacement by a pre-exit endpoint and no deletion of an overshoot source
has occurred. The strict-exit convention is the same as SFT/RFX.

The proof may also be multiplied by a bounded nonnegative initial pair
tag, such as 1_(I!=I'). All martingale identities then hold under that
initial weighting, with the correspondingly weighted terminal square
budgets. No future-conditioned change of compensator is introduced.

## PET3. Synchronized observation and every pressure subsequential limit

For the surviving one-particle population t<tau_R^single, observe only
position by independent Gaussian noise of width epsilon. Write p_(R,e)
for its unnormalized spatial density and nu_(R,e,t,x) for the conditional
law of the actual marks (V,I,M). Define the positive marked pressure

    dLambda_(R,e)
      =(1/2)p_(R,e)^2(v-v')^2
         nu_(R,e,t,x)(dv,di,dm)
         nu_(R,e,t,x)(dv',di',dm')dt dx.

Two independent surviving populations produce exactly the pair stop in
PET1. The Gaussian overlap identity and PET1.2 give

    integral [(m-i)^2+(m'-i')^2] dLambda_(R,e)
                                       <=C_(R,T)(L+L').       (PET3.1)

The unweighted pressure mass is uniformly finite as well: apply the same
bounded-test product to F(D)Z without an error factor. Its positive
transport is g(D)W^2 before exit, while its endpoints and drift cost
C(B_R+T A_R). This fact supplies weak compactness on compact base regions.

Now use M_t=U(t,X_t,V_t), where U is the original CONTINUOUS sharp
profile. For each fixed profile and fixed R, first remove the spatial
observation epsilon. Before the actual exit and under the bounded initial
spatial support of the sharp family, both latent spatial positions and
velocities lie in a fixed compact set. Uniform continuity of U there,
and the Gaussian overlap localization, replace the recorded m by
U(t,x,v), and m' by U(t,x,v'), with an error tending to zero against the
uniformly finite pressure measures. Gaussian tails outside a fixed
enlarged compact set tend to zero; the sharp profile's polynomial growth
pays them if a global test is used.

Therefore EVERY subsequential marked pressure limit Lambda_R satisfies

    integral [(U(t,x,v)-i)^2+(U(t,x,v')-i')^2]dLambda_R
                                      <=C_(R,T)(L+L'),         (PET3.2)

and hence

    integral |U(t,x,v)-U(t,x,v')-(i-i')|^2 dLambda_R
                                      <=C_(R,T)(L+L').         (PET3.3)

This applies to any singular part of that pressure as well, by positive
domination. It does not require that either endpoint have an ordinary
occupation representative, and it does not assert an arbitrary Borel
posterior trace. The value U is the already fixed continuous function.
Identifying Lambda_R with a particular crossing or chart current still
requires that route's own limit/chronology argument.

## PET4. A concrete consequence and the remaining small-gap debt

For the normalized same-time profile, at the same spatial point,

                  |U(t,x,v)-U(t,x,v')|<=|v-v'|^alpha.

Thus for 0<delta<1, PET3.3 implies

    Lambda_R({i!=i', |v-v'|<=delta})
             <=C_(R,T)(L+L')/[1-delta^alpha]^2.      (PET4.1)

For delta=exp(-c/alpha), c>0 fixed, the denominator is a fixed positive
number. With the sharp-family L=O(alpha), this tiny-gap opposite-color
pressure has mass O_(R,T,c)(alpha). For a fixed delta<1, by contrast,
1-delta^alpha is only of order alpha|log delta|; the bound does not tend
to zero. The distinction is essential.

Neither PET3 nor PET4 pays integral |i-i'|/|v-v'| dLambda_R, a velocity-
weighted vector-current mass, or the signed EWR current after removing
its copied horizon. It gives a genuine exact-profile/immutable-label
pressure trace with all killed endpoints retained. The inverse-gap,
receiving-derivative and remaining transport cancellations are still
separate mathematical obligations.
