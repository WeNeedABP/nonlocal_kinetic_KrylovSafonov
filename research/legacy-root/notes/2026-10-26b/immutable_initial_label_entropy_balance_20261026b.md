# Exact full-clock entropy for the immutable initial label

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: complete auxiliary derivation, author checked; independent audit
requested. This gives a simpler exact active residual, with no PDE
color/source/reset errors inside its entropy identity. The near-extremal
solution is used only to constrain its zero-noise information boundary.
No upper estimate for the retained passive current or target theorem is
claimed.

Inputs: LUC `localized_full_clock_unconditional_entropy_20261026b.md`,
hash `e0123876ccc4c6439038930739f4d0b5b178e521`; NCL,
hash `7e42801245a34540bcb5cb80d109c6537602c90c`; UCF,
hash `ec4e71552e60f2255422a2a2f2ed9be295274029`; and EBG,
hash `f6936c1532288f2f5ee5a8e4830979e04d048ea3`. DAC, DCF/SCM,
the repaired Gaussian L1 argument, and all four entropy edges are retained.
The related reveal calculation is
`actual_branch_reveal_entropy_cancellation_20261026b.md`.

Provenance: this author proposed the whole-signed actual-evolution
replacement by the immutable label; `/root/alternative_analysis`
independently reached the same route and requested the direct exact
identity and sharper boundary estimate. `/root` supplied EBG's boundary
argument, adapted below to the exact initial label. This is related
collaborative derivation, not a blind independent proof claim.

## ILE1. The phase law is unchanged; the label never changes

Use LUC's EXISTING continued phase law Z_t=(Y_t,V_t), with Y'=V. Before
geometric exit rho it is the original SCI approximation; afterward it
continues with admissible additive stable noise. The alive/dead flag
may affect its predictable kernel and is never revealed to the Gaussian
observer. The kernel remains even in increments and stable-comparable.
The integration cap T itself creates no exit or dead flag.

Let I be the initial branch label, equiprobable 0 or 1. Keep I unchanged
for every actual path, every actual jump, and after exit. This does not
change the phase law, its kernel, its source record, or its stopping
construction. It changes only the auxiliary color being observed.
The latent prior is the unconditional joint law of (I,alive,Z_t), and
the observation is Z_t plus the independent copied Gaussian. Neither
I, the flag, nor the actual clock is observed.

Let C_h be the full copied covariance Markov process of UCF. Normalize
the fixed logarithmic amplitude average to mass one. Define

    u_I(t,h)=E_copy average_a R(P_t,I;aC_h),
    R(P,I;D)=int [G_(2D)*(I P)]^2/[G_(2D)*P].

The physical color has identically zero jump energy, zero martingale
color coefficient, zero seam J, zero drift/source, and zero reset
variation. A nonjump change of the hidden alive flag changes neither
the phase nor I, so it adds no immediate entropy atom. It only changes
the subsequent admissible phase generator. This construction requires
no globally classical phase function representing I.

The exact identity below in fact holds for any bounded immutable initial
label and any existing phase law of this kind. The binary near-extremal
setup is used only for ILE4's lower bound.

## ILE2. Direct L1 chain rule with a bounded attached label

Use the exact comoving coordinates and pure-jump copied covariance of
UCF, holding t+h fixed. At a frozen actual direction theta,q, write
xi for its transformed direction, W=T(sqrt(q)G), and
ell=xi^T Sigma^(-1)xi for the fixed positive observation covariance.
The actual map is odd and |T(z)|<=L|z|, so E[W|prestate]=0 and
E[W^2|prestate]<=L^2q.

Let p,p_1 be the pre/post Gaussian state densities and c,c_1 their
I-colored densities. Taylor expansion only of the translated Gaussian
gives

    ||p_1-p||_1+||c_1-c||_1<=C q ell,

and each separate norm is at most two. Multiplication by the bounded
ATTACHED I does not differentiate I. In particular there is no velocity
derivative assumption on a color function and no exit-color correction.
Integration of min(1,q ell) against nu(dq) gives C ell^alpha.

The original weak Ito identity for I times a bounded Gaussian test now
gives L1 absolutely continuous unconditional densities in physical time.
I is initial measurable and fixed, so this product has just the passive
state generator; there is no color bracket or source. The perspective's
bounded derivatives on |c|<=p, or its pointwise Lipschitz inequality,
justify the ordinary L1-integrated first-variation chain rule. Phase
moments and unsmoothed phase densities are unnecessary.

At each fixed current channel, its exact perspective identity is

    R_post-R_pre-T_(theta,q)^I
       =B_(theta,q)^I,
    B_(theta,q)^I=int p_1(m_1-m)^2>=0,            (ILE2.1)

where T^I is the passive FIRST VARIATION and m,m_1 are the pre/post
posteriors of I. Both labels are the same immutable I, but its posterior
can change because the phase moves. GPJ or the centered UCF4 bound gives
full-current integrability of B^I at each positive copied horizon.

The copied covariance generator is a revealed covariance change, with
its usual nonnegative insertion loss. The comoving directions match and
transport cancels before either separate commutator is integrated.
On h>=h_0>0 the same-copy inverse-norm dominator and Gaussian continuity
justify the diagonal partition limit exactly as in repaired DFB/UCF.
Here there is no additional BV color seam. No temporal regularity of
the measurable kernel is used.

## ILE3. Exact full-clock identity and finite signed limits

For the current channel let

    L_(theta,q)^I
       =R(P_t,I;aC_h)-R(P_t,I;a(C_h+q ee^T))>=0,
    P_(theta,q)^I=T_(theta,q)^I+L_(theta,q)^I,
    e=(0,theta).

Equivalently, the passive heat-interpolation current has endpoint form

    I_(theta,q)^I=R(P_t^channel,I;aC_h)
                         -R(P_t,I;a(C_h+q ee^T)),

and (ILE2.1) says I_(theta,q)^I-B_(theta,q)^I=P_(theta,q)^I.
It retains the whole negative diffusion and coefficient/color Hessian
current, as well as the whole favorable mixture defect. It has no
Brownian color current or disclosure seam.

Let P_I(t,h) be P_(theta,q)^I integrated over ALL current directions,
ALL q>0, the independent copied covariance, and normalized amplitudes.
Then the exact distributional identity is

    (partial_t-partial_h)u_I=P_I,    h>0.         (ILE3.1)

There is NO PDE source, reset entropy, color-freezing error, or omitted
current charge in (ILE3.1). This is a direct identity for the same actual
continued phase, not deconditioning a nonlinear conditional entropy.

On [0,T] times [h_0,H] it gives exactly

    int_0^T int_(h_0)^H P_I dhdt
      =int_(h_0)^H[u_I(T,h)-u_I(0,h)]dh
          +int_0^T[u_I(t,h_0)-u_I(t,H)]dt.        (ILE3.2)

All four edges remain. For arbitrary latent priors, vanishing independent
Gaussian noise gives

    u_I(t,0):=lim_(h down to0)u_I(t,h)
                              =E[(E[I|Z_t])^2].

The bounded-label variational approximation used in NCL proves this
without phase moments. Bounded convergence in t and boundedness of the
horizontal integrals show that the COMPLETE SIGNED integral in
(ILE3.2) has a finite limit as h_0 decreases to zero. This does not
prove separate absolute h=0 integrability of T^I, L^I, or the original
Hessian/diffusion currents. The insertion part has its own finite
fixed-prior amplitude-telescope budget; subtracting it also yields a
finite signed first-variation limit.

## ILE4. A sharper direct boundary gap for the immutable label

Now impose EBG's actual starting configuration and NCL deficit:
the two deterministic phase starts satisfy

    |y_i|<=r^(1+sigma),   |v_i|<=r,
    delta=E|f(z_I)-I|+Te,
    E|b_t-I|<=delta.

The actual continued phase and physical start time are the same on both
branches. At time zero the color I is EXACTLY binary, so EBG's two-atom
Gaussian estimate and SCM scaling give

    int_0^1[u_I(0,h)-1/4]dh<=C r^sigma.           (ILE4.1)

At all later times Jensen gives u_I(t,h)>=1/4, since E I=1/2 is constant.
Hence the horizontal boundary contribution is at least -C r^sigma,
with no delta error from drifting color means.

At copied horizon one, the continued-phase stable maximal estimate and
Gaussian translation bound used in EBG give, for structural eta,T,r,

    u_I(t,1)<=1/4+C eta+C T eta^(-sigma),
                                                0<=t<=T. (ILE4.2)

No replacement of b by I is needed in this estimate, so there is again
no delta term here. The copy is independent of the actual phase and its
inverse moments supply the translation bound.

For the zero-noise edge choose one deterministic phase function g_t in
[0,1] equal to f on the alive core. Conditional mean optimality gives

    E Var(I|Z_t)<=E|I-g_t(Z_t)|^2
       <=E[1_(alive)|I-f(t_star-t,Z_t)|]+P(rho<=t)
       <=delta+P(rho<=t).

The notation includes the original sign change Y=-X when evaluating f.
Therefore

    u_I(t,0)>=1/2-delta-P(rho<=t).                 (ILE4.3)

This is slightly stronger than obtaining the edge merely by comparing
u_I with the reset color's entropy. Its error is the genuine initial-label
prediction deficit on alive paths, plus the explicit geometric exit
probability. No additional early source stop is hidden in that probability.

Choose eta, then T=T_*, then r<=r_* structurally as EBG does, so the
two errors in (ILE4.2) and P(rho<=T)<=C_exit T sum to at most 1/8.
Combining (ILE4.1)--(ILE4.3) proves the exact signed production bound

    lim_(h_0 down to0) int_0^T int_(h_0)^1 P_I dhdt
                      >=T/8-C r^sigma-T delta.   (ILE4.4)

In particular it has the requested form cT-Cr^sigma-Cdelta and contains
NO square-root color-current error. For sufficiently small initial scale
and deficit it is positive of structural order T. This is a necessary
production statement under the hypothesized near-extremal configuration,
not an upper bound or a PDE counterexample.

At a finite h_0, the missing amount is explicitly at most
h_0+zeta_I(h_0), where

    zeta_I(h_0)=int_0^T[u_I(t,0)-u_I(t,h_0)]dt ->0.

No structural rate for this trace convergence is supplied by this note.

## ILE5. Whole-SIGNED comparison with the actual reset-color residual

The coupled colors b_t and I live on the SAME continued phase law and
observation. The Gaussian color Lipschitz estimate gives

    |u_b(t,h)-u_I(t,h)|<=2E|b_t-I|<=2delta.

Their rectangle boundaries for upper copied horizon one therefore differ
by at most 4delta[(1-h_0)+T]. LUC gives
(partial_t-partial_h)u_b=P_b+E_b, with
||E_b||TV<=C sqrt(T delta)+Cdelta on copied horizons (0,1).
Subtracting the exact identity (ILE3.1),

    |int_rectangle P_b-int_rectangle P_I|
                                  <=C sqrt(T delta)+Cdelta, (ILE5.1)

uniformly in h_0. Both signed limits exist, so the same comparison holds
after h_0 decreases to zero. For upper horizon H the explicit bound is
Cdelta[(H-h_0)+T]+C sqrt(H T delta)+C H delta.

This is a WHOLE SIGNED actual-evolution replacement. It does not assert
pointwise current closeness, an absolute-current comparison, or an
arbitrary frozen-prior all-clock replacement of b by its initial label.
Those stronger statements do not follow from the bounded entropy
difference. The derivative of that small entropy difference can still
oscillate; only its complete rectangle boundary is being used here.

## ILE6. The cleaner remaining problem

The active signed current can now be studied using only the immutable
initial label on the unchanged continued phase. Its exact evolution has
no PDE-color errors, and the near-extremal solution forces the direct
lower bound (ILE4.4). An upper bound smaller than this necessary
production would exclude such a close opposite-color configuration.
No such upper bound is established here.

Revealing I does not produce it: each conditional branch then has the
constant observed color i and every branch passive current vanishes,
while the complete mixed current is minus the reveal-defect derivative
including its copied insertion. ARE shows that this reveal boundary
contains exactly the mixed entropy gap. The simplification is therefore
an exact formulation of the remaining actual transition-law question,
not a way to delete the reveal term.

The target kernel class still permits arbitrary measurable phase/time
dependence. No monotonicity of the coarse Gaussian information or sign
of its passive first variation is assumed. Localization and source costs
have been separated rigorously; the signed evolving-prior estimate and
the final spatial/time/Hölder bridge remain open.
